"""Minimal tolerant MPQ (v1) reader for Warcraft III maps, incl. common protection tricks."""
import struct, zlib, bz2, lzma

def _build_crypt():
    t = [0] * 0x500
    seed = 0x00100001
    for i in range(0x100):
        idx = i
        for _ in range(5):
            seed = (seed * 125 + 3) % 0x2AAAAB
            t1 = (seed & 0xFFFF) << 16
            seed = (seed * 125 + 3) % 0x2AAAAB
            t2 = seed & 0xFFFF
            t[idx] = t1 | t2
            idx += 0x100
    return t
CRYPT = _build_crypt()

def hash_str(s, typ):
    s1, s2 = 0x7FED7FED, 0xEEEEEEEE
    for ch in s.upper().replace('/', '\\').encode('latin-1', 'replace'):
        v = CRYPT[(typ << 8) + ch]
        s1 = (v ^ (s1 + s2)) & 0xFFFFFFFF
        s2 = (ch + s1 + s2 + (s2 << 5) + 3) & 0xFFFFFFFF
    return s1

def decrypt(data, key):
    n = len(data) // 4
    vals = list(struct.unpack('<%dI' % n, data[:n * 4]))
    seed = 0xEEEEEEEE
    for i in range(n):
        seed = (seed + CRYPT[0x400 + (key & 0xFF)]) & 0xFFFFFFFF
        ch = vals[i] ^ ((key + seed) & 0xFFFFFFFF)
        vals[i] = ch
        key = (((~key << 0x15) + 0x11111111) | (key >> 0x0B)) & 0xFFFFFFFF
        seed = (ch + seed + (seed << 5) + 3) & 0xFFFFFFFF
    return struct.pack('<%dI' % n, *vals) + data[n * 4:]

def encrypt(data, key):
    n = len(data) // 4
    vals = list(struct.unpack('<%dI' % n, data[:n * 4]))
    seed = 0xEEEEEEEE
    for i in range(n):
        seed = (seed + CRYPT[0x400 + (key & 0xFF)]) & 0xFFFFFFFF
        ch = vals[i]
        vals[i] = ch ^ ((key + seed) & 0xFFFFFFFF)
        key = (((~key << 0x15) + 0x11111111) | (key >> 0x0B)) & 0xFFFFFFFF
        seed = (ch + seed + (seed << 5) + 3) & 0xFFFFFFFF
    return struct.pack('<%dI' % n, *vals) + data[n * 4:]

F_IMPLODE = 0x100; F_COMPRESS = 0x200; F_ENCRYPTED = 0x10000
F_FIXKEY = 0x20000; F_SINGLE = 0x1000000; F_EXISTS = 0x80000000

class MPQ:
    def __init__(self, path):
        self.data = open(path, 'rb').read()
        d = self.data
        off = 0
        while True:
            off = d.find(b'MPQ\x1a', off)
            if off < 0: raise ValueError('no MPQ header')
            if off % 512 == 0: break
            off += 1
        self.base = off
        (_, hsize, asize, ver, sshift, htpos, btpos, htn, btn) = struct.unpack('<4sIIHHIIII', d[off:off + 32])
        self.sector = 512 << (sshift & 0xFF)
        self.header = dict(hsize=hsize, asize=asize, ver=ver, sshift=sshift, htpos=htpos, btpos=btpos, htn=htn, btn=btn)
        # protected maps may lie about counts; clamp to file
        htn = min(htn, (len(d) - off - htpos) // 16)
        btn = min(btn, (len(d) - off - btpos) // 16)
        ht = decrypt(d[off + htpos: off + htpos + htn * 16], hash_str('(hash table)', 3))
        bt = decrypt(d[off + btpos: off + btpos + btn * 16], hash_str('(block table)', 3))
        self.hashes = [struct.unpack_from('<IIHHI', ht, i * 16) for i in range(htn)]
        self.blocks = [struct.unpack_from('<IIII', bt, i * 16) for i in range(btn)]

    def find(self, name):
        n = len(self.hashes)
        a, b = hash_str(name, 1), hash_str(name, 2)
        start = hash_str(name, 0) % n
        i = start
        while True:
            h1, h2, loc, plat, bi = self.hashes[i]
            if bi == 0xFFFFFFFF: return None
            if h1 == a and h2 == b and bi != 0xFFFFFFFE and bi < len(self.blocks):
                return bi
            i = (i + 1) % n
            if i == start: return None

    def file_key(self, name, bi):
        pos, csize, fsize, flags = self.blocks[bi]
        base = name.replace('/', '\\').split('\\')[-1]
        k = hash_str(base, 3)
        if flags & F_FIXKEY:
            k = ((k + pos) ^ fsize) & 0xFFFFFFFF
        return k

    def _decomp(self, buf, outsize, imploded):
        if len(buf) >= outsize: return buf[:outsize]
        if imploded:
            from explode import explode
            return explode(buf)
        m = buf[0]; buf = buf[1:]
        if m == 0x02: return zlib.decompress(buf)
        if m == 0x10: return bz2.decompress(buf)
        if m == 0x12: return lzma.decompress(buf, format=lzma.FORMAT_ALONE) if False else _lzma(buf)
        if m == 0x08:
            from explode import explode
            return explode(buf)
        raise NotImplementedError('compression 0x%02x' % m)

    def read_block(self, bi, key=None):
        pos, csize, fsize, flags = self.blocks[bi]
        if fsize == 0: return b''
        start = self.base + pos
        raw = self.data[start:start + csize]
        enc = flags & F_ENCRYPTED
        if enc and key is None: raise ValueError('need key')
        comp = flags & (F_COMPRESS | F_IMPLODE)
        if flags & F_SINGLE:
            if enc: raw = decrypt(raw, key)
            return self._decomp(raw, fsize, flags & F_IMPLODE) if comp else raw[:fsize]
        nsec = (fsize + self.sector - 1) // self.sector
        if not comp:
            out = bytearray()
            for s in range(nsec):
                chunk = raw[s * self.sector:(s + 1) * self.sector]
                if enc: chunk = decrypt(chunk, (key + s) & 0xFFFFFFFF)
                out += chunk
            return bytes(out[:fsize])
        tbl = raw[:(nsec + 1) * 4]
        if enc: tbl = decrypt(tbl, (key - 1) & 0xFFFFFFFF)
        offs = struct.unpack('<%dI' % (nsec + 1), tbl)
        out = bytearray()
        for s in range(nsec):
            chunk = raw[offs[s]:offs[s + 1]]
            if enc: chunk = decrypt(chunk, (key + s) & 0xFFFFFFFF)
            want = min(self.sector, fsize - s * self.sector)
            out += self._decomp(chunk, want, flags & F_IMPLODE)
        return bytes(out[:fsize])

    def read(self, name):
        bi = self.find(name)
        if bi is None: return None
        key = self.file_key(name, bi)
        return self.read_block(bi, key)

def _lzma(buf):
    # StormLib LZMA: 5-byte props + 8-byte size
    props = buf[:5]; size = struct.unpack('<Q', buf[5:13])[0]
    d = lzma.LZMADecompressor(format=lzma.FORMAT_RAW, filters=[lzma._decode_filter_properties(lzma.FILTER_LZMA1, props)])
    return d.decompress(buf[13:])[:size]
