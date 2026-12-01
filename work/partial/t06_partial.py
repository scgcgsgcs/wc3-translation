C = {}
def lv(en, vi, val, pre=''):
    return (pre + '|cff00ffff' + en + '|r' + val, pre + '|cff00ffff' + vi + '|r' + val)
def rep(ids, en, vi, vals):
    for i, v in zip(ids, vals):
        C[i] = lv(en, vi, v)
E = '|cff00ffffEffect:|r'
EV = '|cff00ffffHiệu ứng:|r'
C.update({
0: (E+"Increases attack and move speed by {0}%", EV+"Tăng {0}% tốc độ đánh và di chuyển"),
1: (E+"+{0} armor, +{1}% attack damage, negates {2}% of damage taken, +{3}% skill damage", EV+"+{0} giáp, +{1}% sát thương đánh, triệt tiêu {2}% sát thương nhận vào, +{3}% sát thương kỹ năng"),
2: (E+"Increases HP regen by {0}, reduces ninjutsu damage taken by {1}%", EV+"Tăng {0} tốc độ hồi máu, giảm {1}% sát thương nhẫn thuật nhận vào"),
3: (E+"Switches the effects of Universal Pull and Almighty Push", EV+"Đảo hiệu ứng của Vạn Tượng Thiên Dẫn và Thần La Thiên Chinh"),
4: (E+"Temporarily negates damage taken and absorbs some ninjutsu damage", EV+"Tạm thời triệt tiêu sát thương nhận vào, hấp thụ một phần sát thương nhẫn thuật"),
5: (E+"{0}% chance to summon the Six Paths to fight", EV+"{0}% tỉ lệ triệu hồi Lục Đạo chiến đấu"),
6: (E+"Consumes {0} hearts to permanently gain {1} Body and {2}x10k HP, and +{3}% skill damage (cap {4})", EV+"Tiêu hao {0} trái tim, vĩnh viễn nhận {1} Thể và {2} vạn Máu, tăng {3}% sát thương kỹ năng (tối đa {4})"),
7: (E+"Consumes {0} hearts to permanently gain {1} Body and {2}x10k HP, and +{3}% skill damage (cap reached)", EV+"Tiêu hao {0} trái tim, vĩnh viễn nhận {1} Thể và {2} vạn Máu, tăng {3}% sát thương kỹ năng (đã đạt tối đa)"),
8: (E+"Consumes {0} hearts for an extra {1} Body and {2}x10k HP, and +{3}% skill damage (cap {4})", EV+"Tiêu hao {0} trái tim, thêm {1} Thể và {2} vạn Máu, tăng {3}% sát thương kỹ năng (tối đa {4})"),
9: (E+"Marks the target for blood-drawing and starts the ritual. Under the ritual, the one whose blood was drawn also takes {0}% of the damage received. Ritual lasts {1} sec.", EV+"Mục tiêu bị lấy máu, mở nghi thức. Trong nghi thức, khi chịu sát thương thì kẻ bị lấy máu cũng chịu {0}% sát thương. Nghi thức kéo dài {1} giây."),
10: (E+"Travel anywhere through the ground; travel time depends on distance. Immune to all control skills while traveling; interrupted on death. Can be stopped manually.", EV+"Di chuyển ngầm tới bất kỳ đâu, thời gian tùy khoảng cách. Miễn nhiễm mọi kỹ năng khống chế khi di chuyển, bị ngắt khi chết. Có thể dừng thủ công."),
11: (E+"The Mirage Clam continuously releases mist; allies within {0} range take {1}% less damage, and enemies take damage. While in the Clam's range you are immune to {2}% of damage. The Clam lasts {3} sec.", EV+"Thận liên tục tỏa sương mù, đồng minh trong phạm vi {0} giảm {1}% sát thương nhận vào, đồng thời gây sát thương kẻ địch. Trong phạm vi Thận, bản thân miễn {2}% sát thương. Thận tồn tại {3} giây."),
12: (E+"Makes allies within {0} range invulnerable for {1} sec.", EV+"Cho đồng minh trong phạm vi {0} bất tử trong {1} giây."),
})
rep([13,14,15], 'Cooldown:', 'Hồi chiêu:', ['23','26','29'])
rep(list(range(16,31))+[32,33], 'Cooldown:', 'Thời gian hồi chiêu:', ['0.1','102','108','114','17','200','21','27','36','37','38','39','66','72','78','84','96'])
C[31] = lv('Cooldown:', 'Thời gian hồi chiêu:', '8 (Mark does not trigger cooldown)')
C[31] = (C[31][0], '|cff00ffffThời gian hồi chiêu:|r8 (Dấu không tính hồi chiêu)')
rep([34,35,36,37,38,39,40,41], 'Cooldown:', 'Hồi chiêu:', ['0.5','13','4','40','42','44','5','6'])
rep(range(42,52), 'Chance:', 'Tỉ lệ:', ['%d%%' % n for n in range(16,26)])
rep([52,53,54,55,56], 'Clone Chance:', 'Tỉ lệ phân thân:', ['10%','13%','16%','19%','7%'])
C[57] = lv('Clone Stats:', 'Thuộc tính phân thân:', '')
C[57] = (C[57][0]+'Deals {0}% damage, takes {1}x damage', C[57][1]+'Gây {0}% sát thương, nhận {1} lần sát thương')
C[58] = lv('Clone Duration:', 'Thời gian phân thân:', '5')
rep(range(59,69), 'Clone Count:', 'Số phân thân:', ['10','11','12','3','4','5','6','7','8','9'])
C.update({
69: ("|cff00ffffActivation Effect:|r+{0}% skill damage, {1}% chance to call lightning dealing {2}+{3}*Jutsu damage (|cffff3333ninjutsu damage|r)", "|cff00ffffHiệu ứng kích hoạt:|r+{0}% sát thương kỹ năng, {1}% tỉ lệ phóng sét gây {2}+{3}*Thuật sát thương (|cffff3333sát thương nhẫn thuật|r)"),
70: ("|cff00ffffFires {0} lightning bolts dealing {1}x All Stats damage.|r", "|cff00ffffPhóng {0} tia sét gây sát thương bằng {1} lần Toàn thuộc tính.|r"),
})
rep([71,72,73], 'Max Stacks:', 'Cộng dồn tối đa:', ['3','4','5'])
rep([74,75,76,77], 'Summon Count:', 'Số lượng triệu hồi:', ['1|cffccffff','2|cffccffff','3|cffccffff','4|cffccffff'])
C.update({
78: ("|cff00ffffCold - attack speed reduced, move speed increased, {0}% chance to be frozen.", "|cff00ffffLạnh giá - giảm tốc độ đánh, tăng tốc độ di chuyển, {0}% tỉ lệ bị đóng băng."),
79: ("|cff00ffffStats:|rHP Regen +{0}", "|cff00ffffThuộc tính:|rHồi máu +{0}"),
80: ("|cff00ffffStats:|rTech +{0} Jutsu +{1}", "|cff00ffffThuộc tính:|rKỹ +{0} Thuật +{1}"),
81: ("|cff00ffffStats:|rJutsu +{0}", "|cff00ffffThuộc tính:|rThuật +{0}"),
82: ("|cff00ffffStats:|rJutsu +{0} Skill damage +{1}%", "|cff00ffffThuộc tính:|rThuật +{0} Sát thương kỹ năng +{1}%"),
83: ("|cff00ffffToggle Effect:|rNegates {0}% of damage taken, +{1} All Stats, +{2}% attack and move speed; drains {3}% HP and Chakra per second, turns off automatically when HP or Chakra runs low.", "|cff00ffffHiệu ứng khi bật:|rTriệt tiêu {0}% sát thương nhận vào, +{1} Toàn thuộc tính, +{2}% tốc độ đánh và di chuyển; mỗi giây tiêu hao {3}% Máu và Chakra, tự tắt khi Máu hoặc Chakra không đủ."),
84: ("|cff00ffffNinjutsu Res:|r-{0}%({1}%)", "|cff00ffffKháng nhẫn thuật:|r-{0}%({1}%)"),
})
rep([85,86,87], 'Skill Damage Bonus:', 'Tăng sát thương kỹ năng:', ['3%','4%','5%'])
C.update({
88: ("|cff00ffffSkill Damage:|r+{0}%", "|cff00ffffSát thương kỹ năng:|r+{0}%"),
89: ("|cff00ffffExtra Skill Cost:|r1500+{0}% HP", "|cff00ffffTiêu hao thêm khi dùng kỹ năng:|r1500+{0}% Máu"),
90: ("|cff00ffffExtra Skill Cost:|r2% HP", "|cff00ffffTiêu hao thêm khi dùng kỹ năng:|r2% Máu"),
91: ("|cff00ffffExtra Skill Cost:|r3000+{0}% HP", "|cff00ffffTiêu hao thêm khi dùng kỹ năng:|r3000+{0}% Máu"),
92: ("|cff00ffffExtra Skill Cost:|r500+{0}% HP", "|cff00ffffTiêu hao thêm khi dùng kỹ năng:|r500+{0}% Máu"),
})
rep(range(93,99), 'Armor:', 'Giáp:', ['10','100','150','30','300','60'])
rep(range(99,104), 'Negation Rate:', 'Tỉ lệ triệt tiêu:', ['100%','60%','70%','80%','90%'])
C[104] = lv('Duration:', 'Thời gian duy trì:', '1+({0}*skill level)')
C[104] = (C[104][0], '|cff00ffffThời gian duy trì:|r1+({0}*cấp kỹ năng)')
rep(range(105,120), 'Duration:', 'Thời gian duy trì:', ['1.2','1.4','1.6','1.8','11','14','2.2','2.4','2.6','2.8','22','24','26','28','32'])
# ---- chunk 2: 120-299
rep(range(120,126), 'Duration:', 'Thời gian duy trì:', ['34','36','38','7','80','9'])
rep([126,127], 'Duration:', 'Thời gian duy trì:', ['24','28'])
rep([128,129,130], 'Armor Granted (Self/Allies):', 'Giáp cung cấp (Bản thân/Đồng minh):', ['200({0})','500({0})','800({0})'])
C[131] = ("|cff00ffff+{0}% HP regen. Area deals {1}% HP damage over time. Slows {2}%|r", "|cff00ffff+{0}% hồi máu. Gây sát thương liên tục {1}% Máu trong phạm vi. Làm chậm {2}%|r")
C[132] = lv('Attack/Move Speed:', 'Tốc độ đánh/di chuyển:', '+{0}%')
rep([133,134,135], 'Attack Damage Bonus:', 'Tăng sát thương đánh:', ['10%','15%','20%'])
C[136] = lv('Attack Damage:', 'Sát thương đánh:', '+{0}|cffccffff')
C[137] = lv('Attack Bonus:', 'Cộng tấn công:', '80')
C[138] = lv('Attack Increase:', 'Tăng tấn công:', '1500')
rep([139,140,141], 'Attack Speed Bonus:', 'Tăng tốc độ đánh:', ['15%','20%','25%'])
E1='|cff00ffffEffect 1:|r'; V1='|cff00ffffHiệu ứng 1:|r'
E2='|cff00ffffEffect 2:|r'; V2='|cff00ffffHiệu ứng 2:|r'
E3='|cff00ffffEffect 3:|r'; V3='|cff00ffffHiệu ứng 3:|r'
NJ='(|cffff3333ninjutsu damage|r)'; NJV='(|cffff3333sát thương nhẫn thuật|r)'
PH='(|cffff3333physical damage|r)'; PHV='(|cffff3333sát thương vật lý|r)'
C.update({
142: (E1+"Taking damage has a chance to release a Paper Clone, negating {0}% of the damage.", V1+"Khi chịu sát thương có tỉ lệ tung Phân thân giấy, triệt tiêu {0}% sát thương."),
143: (E1+"On lethal damage, restores {0}% HP and takes no damage for {1} sec. Cooldown {2} sec.", V1+"Khi chịu sát thương chí mạng, hồi {0}% Máu, không nhận sát thương trong {1} giây, hồi chiêu {2} giây."),
144: (E1+"+{0}% attack damage, {1}% chance to deal a {2}x critical strike", V1+"+{0}% sát thương đánh, {1}% tỉ lệ chí mạng {2} lần"),
145: (E1+"+{0}% attack and move speed, {1}% chance to evade physical attacks", V1+"+{0}% tốc độ đánh và di chuyển, {1}% tỉ lệ né đòn vật lý"),
146: (E1+"+{0} attack damage, {1}% chance to deal a {2}x critical strike", V1+"+{0} sát thương đánh, {1}% tỉ lệ chí mạng {2} lần"),
147: (E1+"Damage dealt to enemies applies deadly poison, dealing {1}*Jutsu damage over {0} sec. "+NJ, V1+"Sát thương gây ra kèm kịch độc, trong {0} giây gây {1}*Thuật sát thương "+NJV),
148: (E1+"+{0}% evasion chance, +{1} All Stats|cffccffff", V1+"+{0}% tỉ lệ né tránh, +{1} Toàn thuộc tính|cffccffff"),
149: (E1+"+{0} HP regen, reduces physical damage taken by {1}%", V1+"+{0} hồi máu, giảm {1}% sát thương vật lý nhận vào"),
150: (E1+"+{0} HP regen, reduces physical and ninjutsu damage taken by {1}%", V1+"+{0} hồi máu, giảm {1}% sát thương vật lý và nhẫn thuật nhận vào"),
151: (E1+"+{0} HP regen, negates {1}% physical damage and {2}% magic damage, {3}% damage negation, +{4}% damage output", V1+"+{0} hồi máu, triệt tiêu {1}% sát thương vật lý, {2}% sát thương phép, triệt tiêu {3}% sát thương, +{4}% sát thương gây ra"),
152: (E1+"Every {0}% HP lost grants +{1}% damage output.", V1+"Mỗi {0}% Máu mất đi tăng {1}% sát thương gây ra."),
153: (E1+"Physical attacks deal +{0}% damage, with a {1}% chance to deal an extra {2}*Body damage "+PH, V1+"Đòn đánh vật lý tăng {0}% sát thương, {1}% tỉ lệ gây thêm {2}*Thể sát thương "+PHV),
154: (E1+"Special {0} HP regen, reduces physical damage taken by {1}%", V1+"Đặc biệt {0} hồi máu, giảm {1}% sát thương vật lý nhận vào"),
155: (E3+"13% chance to increase damage dealt by {0}%", V3+"13% tỉ lệ tăng {0}% sát thương gây ra"),
156: (E3+"18% chance to increase damage dealt by {0}%", V3+"18% tỉ lệ tăng {0}% sát thương gây ra"),
157: (E3+"8% chance to increase damage dealt by {0}%", V3+"8% tỉ lệ tăng {0}% sát thương gây ra"),
158: (E3+"Skill damage +{0}%", V3+"Sát thương kỹ năng +{0}%"),
159: (E3+"Attacks have a {0}% chance to deal {1}x damage, {2}% evasion chance", V3+"Đòn đánh có {0}% tỉ lệ gây {1} lần sát thương, {2}% tỉ lệ né tránh"),
160: (E3+"Casting a skill has a ({0}*that skill's level)% chance to reset its cooldown", V3+"Thi triển kỹ năng có ({0}*cấp kỹ năng đó)% tỉ lệ làm mới hồi chiêu của nó"),
161: (E3+"Automatically enters Tailed Beast Form 2 when HP falls below {0}%", V3+"Tự động chuyển sang Vĩ Thú Hóa trạng thái 2 khi Máu dưới {0}%"),
162: (E3+"Dealing damage has a {0}% chance to raise coral under the target, dealing {1}% of Coral Ripple Rise damage", V3+"Khi gây sát thương có {0}% tỉ lệ mọc san hô dưới chân mục tiêu, sát thương bằng {1}% San Hô Liên Thăng"),
163: (E2+"30% chance to increase damage by {0}%", V2+"30% tỉ lệ tăng {0}% sát thương"),
164: (E2+"Damage taken consumes some Chakra to negate part of it.|cff00ffff", V2+"Sát thương nhận vào tiêu hao một ít Chakra để triệt tiêu một phần.|cff00ffff"),
165: (E2+"While continuously in combat, damage output increases by {1}% every {0} sec (max {2}%); ends on death or leaving combat.", V2+"Khi liên tục ở trạng thái chiến đấu, mỗi {0} giây tăng {1}% sát thương gây ra (tối đa {2}%), kết thúc khi chết hoặc rời chiến đấu."),
166: (E2+"Increases damage of Monstrous Strength Punch and Heavenly Foot of Pain by {0}%", V2+"Tăng {0}% sát thương Quái Lực Quyền và Thống Thiên Cước"),
167: (E2+"Increases Wing Blades damage by {0}%, with a {1}% chance to cast it repeatedly", V2+"Tăng {0}% sát thương Lưỡi cánh, {1}% tỉ lệ thi triển liên tiếp"),
168: (E2+"Attacks have a {0}% chance to deal an extra {1}*Tech damage "+NJ, V2+"Đòn đánh có {0}% tỉ lệ gây thêm {1}*Kỹ sát thương "+NJV),
169: (E2+"Attacks have a {0}% chance to deal an extra {1}*Tech damage "+PH, V2+"Đòn đánh có {0}% tỉ lệ gây thêm {1}*Kỹ sát thương "+PHV),
170: (E2+"Physical attacks have a {0}% chance to stun the target, dealing {1}*Body damage plus {2}% of the target's HP to normal units "+PH, V2+"Đòn đánh vật lý có {0}% tỉ lệ làm choáng mục tiêu, gây {1}*Thể sát thương, với đơn vị thường gây thêm {2}% Máu mục tiêu "+PHV),
171: (E2+"Negates {1}% of damage taken while HP is below {0}%.", V2+"Triệt tiêu {1}% sát thương nhận vào khi Máu dưới {0}%."),
172: (E2+"Automatically enters Tailed Beast Form 2 when HP falls below {0}%.", V2+"Tự động chuyển sang Vĩ Thú Hóa trạng thái 2 khi Máu dưới {0}%."),
173: (E+"Stuns for {0} sec on hit; for {1} sec attacks have a {2}% chance to miss.", EV+"Choáng {0} giây khi trúng, trong {1} giây có {2}% tỉ lệ đánh trượt."),
174: (E+"+{0}% damage output", EV+"+{0}% sát thương gây ra"),
175: (E+"+{0}% max HP, reduces damage taken by {1}+{2}%, minimum {3} damage taken.", EV+"+{0}% Máu tối đa, giảm {1}+{2}% sát thương nhận vào, nhận tối thiểu {3} sát thương."),
176: (E+"+{0}% damage output and damage negation, instantly resets Getsuga Tensho and amplifies skill effects.", EV+"+{0}% sát thương gây ra và triệt tiêu sát thương, lập tức làm mới Getsuga Tensho và cường hóa hiệu ứng kỹ năng."),
177: (E+"Negates {0}% ninjutsu damage, +{1} HP regen, {2}% chance to deal {3}*Tech damage", EV+"Triệt tiêu {0}% sát thương nhẫn thuật, +{1} hồi máu, {2}% tỉ lệ gây {3}*Kỹ sát thương"),
178: (E+"+{0}% Water Release skill damage, reduces enemy attack and move speed by {1}%", EV+"+{0}% sát thương kỹ năng Thủy Độn, giảm {1}% tốc độ đánh và di chuyển của kẻ địch"),
179: (E+"Invulnerable for {0} sec during the swap.", EV+"Bất tử {0} giây trong lúc hoán đổi."),
180: (E+"Physical attacks deal +{0}% damage, with a {1}% chance to deal {2}% splash damage", EV+"Đòn đánh vật lý tăng {0}% sát thương, {1}% tỉ lệ gây {2}% sát thương lan"),
181: (E+"Physical attacks deal +{0}% damage, with a {1}% chance to deal an extra {2}*Body damage "+PH, EV+"Đòn đánh vật lý tăng {0}% sát thương, {1}% tỉ lệ gây thêm {2}*Thể sát thương "+PHV),
182: (E+"Stuns the target for {0} sec, weakening its attack damage by {1}% and armor by {2}", EV+"Choáng mục tiêu {0} giây, giảm {1}% sát thương đánh và {2} giáp của nó"),
183: ("|cff00ffffCast Special:|rEach use of Water Release: Water Gun Jutsu adds {0}% damage, up to {1}%", "|cff00ffffĐặc biệt:|rMỗi lần dùng Thủy Độn: Thủy Thiết Pháo Chi Thuật tăng {0}% sát thương, tối đa {1}%"),
184: ("|cff00ffffCast Target:|rTen-Tails (must be a player-created Ten-Tails)", "|cff00ffffMục tiêu thi triển:|rThập Vĩ (phải là Thập Vĩ do người chơi tạo)"),
185: ("|cff00ffffCast Type:|rNo target/Follow-up combo |cffff3333physical damage|r", "|cff00ffffLoại thi triển:|rKhông mục tiêu/Liên kích nối tiếp |cffff3333sát thương vật lý|r"),
186: ("|cff00ffffCast Type:|rPoint direction |cffff3333ninjutsu damage", "|cff00ffffLoại thi triển:|rHướng chỉ định |cffff3333sát thương nhẫn thuật"),
187: ("|cff00ffffCast Type:|rPoint direction |cffff3333chaos damage", "|cff00ffffLoại thi triển:|rHướng chỉ định |cffff3333sát thương hỗn loạn"),
188: ("|cff00ffffCast Type:|rPoint area |cffff0000ninjutsu damage|r", "|cff00ffffLoại thi triển:|rVùng chỉ định |cffff0000sát thương nhẫn thuật|r"),
189: ("|cff00ffffCast Type:|rState |cffff3333ninjutsu damage|r", "|cff00ffffLoại thi triển:|rTrạng thái |cffff3333sát thương nhẫn thuật|r"),
190: ("|cff00ffffCast Type:|rTarget area", "|cff00ffffLoại thi triển:|rVùng mục tiêu"),
191: ("|cff00ffffCast Type:|rInstant/Empower", "|cff00ffffLoại thi triển:|rTức thì/Cường hóa"),
192: ("|cff00ffffCast Type:|rInstant/State", "|cff00ffffLoại thi triển:|rTức thì/Trạng thái"),
193: ("|cff00ffffCast Type:|rInstant/State |cffff3333ninjutsu damage|r", "|cff00ffffLoại thi triển:|rTức thì/Trạng thái |cffff3333sát thương nhẫn thuật|r"),
194: ("|cff00ffffCast Type:|rPassive", "|cff00ffffLoại thi triển:|rBị động"),
195: ("|cff00ffffCast Type:|rSelect |cffff3333ninjutsu damage|r", "|cff00ffffLoại thi triển:|rChọn |cffff3333sát thương nhẫn thuật|r"),
})
rep([196,197], 'Cast Range:', 'Tầm thi triển:', ['1600','3200'])
for i, v in [(198,'10'),(204,'20'),(206,'30'),(207,'40'),(209,'50')]:
    C[i] = ('|cff00ffffChakra Cost:|r%s+{0}%% Chakra' % v, '|cff00ffffTiêu hao Chakra:|r%s+{0}%% Chakra' % v)
rep([199,200,201,202,203,205,208,210,211,212], 'Chakra Cost:', 'Tiêu hao Chakra:', ['105+{0}%','120+{0}%','135+{0}%','15+{0}%','150+{0}%','30+{0}%','45+{0}%','60+{0}%','75+{0}%','90+{0}%'])
C[213] = ('|cff00ffffChakra Cost:|rDamage negated*{0}', '|cff00ffffTiêu hao Chakra:|rSát thương triệt tiêu*{0}')
C[214] = lv('Physical Res:', 'Kháng vật lý:', '-{0}%({1}%)')
rep(range(215,220), 'Physical Resistance:', 'Kháng vật lý:', ['30%','40%','45%','60%','80%'])
SE='|cff00ffffSpecial Effect:|r'; SV='|cff00ffffHiệu ứng đặc biệt:|r'
C.update({
220: ("|cff00ffffSpecial Skill:|rRoot Strike - adds {0}*Tech damage from the main body", "|cff00ffffKỹ năng đặc biệt:|rRễ cây đập - thêm {0}*Kỹ sát thương của bản thể"),
221: (SE+"12% chance to reset a skill cooldown once", SV+"12% tỉ lệ làm mới hồi chiêu kỹ năng một lần"),
222: (SE+"6% chance to reset a skill cooldown once", SV+"6% tỉ lệ làm mới hồi chiêu kỹ năng một lần"),
223: (SE+"Stuns the main target for {0} sec, reduces armor of units hit by {1} for {2} sec.", SV+"Choáng mục tiêu chính {0} giây, giảm {1} giáp của các đơn vị trúng đòn trong {2} giây."),
224: (SE+"Stuns the main target for {0} sec, reduces armor of units hit by {1} for {2} sec.", SV+"Choáng mục tiêu chính {0} giây, giảm {1} giáp của các đơn vị trúng đòn trong {2} giây."),
225: (SE+"Reduces own attack and move speed by {0}%", SV+"Giảm {0}% tốc độ đánh và di chuyển của bản thân"),
226: (SE+"Reduces the target's attack and move speed by {0}% and attack damage by {1}% for {2}/{3} sec", SV+"Giảm {0}% tốc độ đánh và di chuyển và {1}% sát thương đánh của mục tiêu trong {2}/{3} giây"),
227: (SE+"Reduces target armor by {0}", SV+"Giảm {0} giáp của mục tiêu"),
228: (SE+"Reduces attack and move speed of enemies in the area by {0}%", SV+"Giảm {0}% tốc độ đánh và di chuyển của kẻ địch trong phạm vi"),
229: (SE+"Stuns enemies within {0} range, reduces damage taken by allies in the area by {1}+{2}%, and reduces attack and move speed of enemies entering the area by {3}%", SV+"Làm choáng kẻ địch trong phạm vi {0}, giảm {1}+{2}% sát thương nhận vào của đồng minh trong vùng, giảm {3}% tốc độ đánh và di chuyển của kẻ địch đi vào vùng"),
230: (SE+"The Splitting Dog splits on death; split dogs deal {0}% less damage.", SV+"Chó phân tách tách ra khi chết, sau khi tách gây ít hơn {0}% sát thương."),
231: (SE+"Clones can use Tailed Beast Blast and Tailed Beast Stomp", SV+"Phân thân có thể dùng Vĩ Thú Pháo và Vĩ Thú Giẫm Đạp"),
232: (SE+"After activating, click the Rinnegan to use new jutsu", SV+"Sau khi kích hoạt, nhấn Rinnegan để dùng nhẫn thuật mới"),
233: (SE+"Takes no damage while active, costs {0}% HP", SV+"Không nhận sát thương khi kích hoạt, tiêu hao {0}% Máu"),
234: (SE+"Can temporarily block enemy advance", SV+"Có thể tạm thời chặn đường tiến của kẻ địch"),
235: (SE+"Draws nearby enemies to attack the Panda", SV+"Thu hút kẻ địch xung quanh tấn công Gấu trúc"),
236: (SE+"Immune to most control effects, unleashes a combo every {0} sec", SV+"Miễn nhiễm phần lớn hiệu ứng khống chế, mỗi {0} giây tung một đợt liên kích"),
237: (SE+"Skill damage reduced by {0}%", SV+"Giảm {0}% sát thương kỹ năng"),
238: (SE+"Lasers that hit a target split into {0} lasers, each dealing {1}% damage", SV+"Laser trúng mục tiêu tách thành {0} tia, mỗi tia gây {1}% sát thương"),
239: (SE+"The soul restores {0}% of your HP and {1}% of your Chakra", SV+"Linh hồn hồi {0}% Máu và {1}% Chakra cho bản thân"),
240: (SE+"Physical attacks have a {0}% chance to trigger a Body Flicker strike dealing ({1}*Tech) damage "+PH, SV+"Đòn đánh vật lý có {0}% tỉ lệ tung đòn Thuấn Thân gây ({1}*Kỹ) sát thương "+PHV),
241: (SE+"Stuns within {0} range of the target; Ice Mirrors created on cast work like Ice Rock Hall Void, at half damage", SV+"Gây choáng trong phạm vi {0} quanh mục tiêu, Băng Kính tạo ra khi thi triển có hiệu ứng như Băng Nham Đường Vô, sát thương giảm một nửa"),
242: (SE+"The Crab spits foam that lowers enemy hit chance by {0}% and removes some negative effects from allies", SV+"Cua phun bọt làm giảm {0}% tỉ lệ trúng của kẻ địch, đồng thời xóa một số hiệu ứng bất lợi khỏi đồng minh"),
243: (SE+"Units caught in the web have attack and move speed reduced by {0}%", SV+"Đơn vị dính mạng nhện giảm {0}% tốc độ đánh và di chuyển"),
244: (SE+"Knocks back; combo damage increases by {0}% per hit", SV+"Gây đẩy lùi, sát thương liên kích tăng dần {0}%"),
245: ("|cff00ffffSpecial:|rCan return into Zetsu's main body", "|cff00ffffĐặc biệt:|rCó thể trở về bản thể Zetsu"),
})
rep([246,247,248], 'HP Increase:', 'Tăng Máu:', ['3000','6000','9000'])
rep(range(249,255), 'HP:', 'Máu:', ['1000','12000','3000','500','50000','6000'])
rep([255,256,257], 'HP Increase:', 'Tăng Máu:', ['2000','4000','6000'])
rep(range(258,264), 'HP Regen Rate:', 'Tốc độ hồi máu:', ['1000','150','25','300','50','600'])
rep([264,265,266], 'HP Regen:', 'Hồi máu:', ['3%','4%','5%'])
rep(range(267,277), 'White Zetsu Armor:', 'Giáp Zetsu Trắng:', ['11','14','17','20','23','26','29','32','35','8'])
rep(range(277,287), 'White Zetsu HP:', 'Máu Zetsu Trắng:', ['1200','1600','2000','2400','2800','3200','3600','4000','500','800'])
C[287] = lv('Type:', 'Loại:', '')
C[287] = (C[287][0]+'Single target', C[287][1]+'Đơn mục tiêu')
C[288] = ('|cff00ffffSelf:|rAll Stats +{0}|cffccffff', '|cff00ffffBản thân:|rToàn thuộc tính +{0}|cffccffff')
rep([289,290], 'Drop Count:', 'Số lần rơi:', ['15','30'])
PE='|cff00ffffPassive Effect:|r'; PV='|cff00ffffHiệu ứng bị động:|r'
C.update({
291: (PE+"Reduces physical damage taken by {0}%, +{1} HP regen; below {2}% HP, regenerates HP at {3}% speed", PV+"Giảm {0}% sát thương vật lý nhận vào, +{1} hồi máu, khi Máu dưới {2}% hồi máu với tốc độ {3}%"),
292: (PE+"+{0}%+({1}) evasion, skill damage +{2}%+({3})", PV+"+{0}%+({1}) né tránh, sát thương kỹ năng +{2}%+({3})"),
293: (PE+"+{0}% skill damage, negates {1}% physical damage", PV+"+{0}% sát thương kỹ năng, triệt tiêu {1}% sát thương vật lý"),
294: (PE+"+{0}% attack damage, negates {1}% physical damage", PV+"+{0}% sát thương đánh, triệt tiêu {1}% sát thương vật lý"),
295: (PE+"+{0}% attack speed, +{1}% evasion chance, {2}% chance to deal {3}*Tech damage", PV+"+{0}% tốc độ đánh, +{1}% tỉ lệ né tránh, {2}% tỉ lệ gây {3}*Kỹ sát thương"),
296: (PE+"+{0}% evasion and +{1} move speed", PV+"+{0}% né tránh và +{1} tốc độ di chuyển"),
297: (PE+"+{0}% evasion, skill damage +{1}%", PV+"+{0}% né tránh, sát thương kỹ năng +{1}%"),
298: (PE+"+{0} attack damage, +{1}% Flying Thunder God Slash damage", PV+"+{0} sát thương đánh, +{1}% sát thương Phi Lôi Thần Trảm Sát Thuật"),
299: (PE+"+{0} attack damage, +{1}% Flying Thunder God Slash damage", PV+"+{0} sát thương đánh, +{1}% sát thương Phi Lôi Thần Trảm Sát Thuật"),
})
# ---- chunk 3: 300-469
C.update({
300: (PE+"+{0} attack damage, negates {1}% physical damage", PV+"+{0} sát thương đánh, triệt tiêu {1}% sát thương vật lý"),
301: (PE+"Damage dealt to enemies applies deadly poison, dealing {1}*Jutsu damage over {0} sec "+NJ, PV+"Sát thương gây ra kèm kịch độc, trong {0} giây gây {1}*Thuật sát thương "+NJV),
302: (PE+"Negates {0}% ninjutsu damage, negates {1}% of damage taken, physical attacks have a {2}% chance to deal {3}*Jutsu damage", PV+"Triệt tiêu {0}% sát thương nhẫn thuật, triệt tiêu {1}% sát thương nhận vào, đòn đánh vật lý có {2}% tỉ lệ gây {3}*Thuật sát thương"),
303: (PE+"Negates {0}% ninjutsu damage, negates {1}% of damage taken, physical attacks have a {2}% chance to deal {3}*Jutsu damage "+NJ, PV+"Triệt tiêu {0}% sát thương nhẫn thuật, triệt tiêu {1}% sát thương nhận vào, đòn đánh vật lý có {2}% tỉ lệ gây {3}*Thuật sát thương "+NJV),
304: (PE+"Negates {0}% ninjutsu damage, physical attacks have a {1}% chance to deal {2}*Jutsu damage", PV+"Triệt tiêu {0}% sát thương nhẫn thuật, đòn đánh vật lý có {1}% tỉ lệ gây {2}*Thuật sát thương"),
305: (PE+"Negates {0}% physical damage and {1}% ninjutsu damage", PV+"Triệt tiêu {0}% sát thương vật lý và {1}% sát thương nhẫn thuật"),
306: (PE+"Negates {0}% physical damage, extra +{1} Body and Tech", PV+"Triệt tiêu {0}% sát thương vật lý, thêm +{1} Thể và Kỹ"),
307: (PE+"Negates {0}% magic damage, physical attacks have a {1}% chance to deal {2}*Jutsu damage", PV+"Triệt tiêu {0}% sát thương phép, đòn đánh vật lý có {1}% tỉ lệ gây {2}*Thuật sát thương"),
308: (PE+"+{0}% evasion chance, {1}% chance to deal {2}*Tech damage", PV+"+{0}% tỉ lệ né tránh, {1}% tỉ lệ gây {2}*Kỹ sát thương"),
309: (PE+"+{0}% evasion chance, {1}% chance to deal {2}*Tech damage "+NJ, PV+"+{0}% tỉ lệ né tránh, {1}% tỉ lệ gây {2}*Kỹ sát thương "+NJV),
310: (PE+"+{0}% evasion chance, physical attacks have a {1}% chance to deal a {2}x critical strike", PV+"+{0}% tỉ lệ né tránh, đòn đánh vật lý có {1}% tỉ lệ chí mạng {2} lần"),
311: (PE+"+{0}% skill damage, physical attacks have a {1}% chance to deal {2}*Jutsu damage "+NJ, PV+"+{0}% sát thương kỹ năng, đòn đánh vật lý có {1}% tỉ lệ gây {2}*Thuật sát thương "+NJV),
312: (PE+"+{0} Body per heart collected", PV+"Mỗi trái tim tích lũy tăng {0} Thể"),
313: (PE+"Extra +{0} Body per heart collected", PV+"Mỗi trái tim tích lũy tăng thêm {0} Thể"),
314: (PE+"Physical attacks have a {0}% chance to unleash Monstrous Strength, stunning the target for {1} sec and dealing {2}*(Body+Tech) damage "+PH, PV+"Đòn đánh vật lý có {0}% tỉ lệ tung Quái Lực, làm choáng mục tiêu {1} giây và gây {2}*(Thể+Kỹ) sát thương "+PHV),
315: (PE+"Physical attacks have a {0}% chance to paralyze, extra +{1} attack damage", PV+"Đòn đánh vật lý có {0}% tỉ lệ gây tê liệt, thêm +{1} sát thương đánh"),
316: (PE+"Physical attacks convert {0}% of damage into HP, with a {1}% chance to drain {2} Chakra and deal {3}*(Body+Tech) damage "+PH, PV+"Đòn đánh vật lý hút {0}% sát thương thành Máu, {1}% tỉ lệ hút {2} Chakra và gây {3}*(Thể+Kỹ) sát thương "+PHV),
317: (PE+"When attacked, {0}% chance to enter Hollowfication; {1}% chance to deal {2}*Tech damage", PV+"Khi bị tấn công có {0}% tỉ lệ Hư hóa, {1}% tỉ lệ gây {2}*Kỹ sát thương"),
318: (PE+"Extra +{0} Jutsu, reduces physical damage taken by {1}%, +{2}% evasion, physical attacks have a {3}% chance to deal {4}*Tech physical damage", PV+"Thêm +{0} Thuật, giảm {1}% sát thương vật lý nhận vào, +{2}% né tránh, đòn đánh vật lý có {3}% tỉ lệ gây {4}*Kỹ sát thương vật lý"),
})
rep(range(319,326), 'Cast Range:', 'Tầm thi triển:', ['400','450','500','600','650','700','800'])
C[326] = lv('Distance:', 'Khoảng cách:', '1000')
C[327] = ('|cff00ffffDistance:|rGlobal', '|cff00ffffKhoảng cách:|rToàn bản đồ')
rep([328,329,330], 'Damage Output:', 'Sát thương gây ra:', ['10%','30%','40%'])
C.update({
331: ("|cff00ffffDeals {0}+{1}x All Stats damage along the path, {2}x All Stats damage on explosion|r", "|cff00ffffGây {0}+{1} lần Toàn thuộc tính sát thương trên đường bay, nổ gây {2} lần Toàn thuộc tính|r"),
332: ("|cff00ffffSpeed:|r-{0}%({1}%)", "|cff00ffffTốc độ:|r-{0}%({1}%)"),
333: ("|cff00ffffDeals {0}+{1}x All Stats damage.|r", "|cff00ffffGây {0}+{1} lần Toàn thuộc tính sát thương.|r"),
334: ("|cff00ffffExtra Skills:|rSix Paths Assist, Switch Gravity", "|cff00ffffKỹ năng thêm:|rLục Đạo Hỗ Trợ, Đổi lực hút"),
335: ("|cff00ffffChakra Cost:|r150/sec", "|cff00ffffTiêu hao Chakra:|r150/giây"),
336: ("|cff80ffff(Values in brackets are extra bonuses from Bird Ride)|r", "|cff80ffff(Trong ngoặc là cộng thêm khi Cưỡi chim)|r"),
337: ("|cff80ffffMifune and Hanzo together.|r", "|cff80ffffBộ đôi Mifune và Hanzo.|r"),
338: ("|cff80ffffJinchuriki empowering each other.|r", "|cff80ffffCác Jinchuriki tương trợ lẫn nhau.|r"),
339: ("|cff80ffffThe team led by Sasuke.|r", "|cff80ffffĐội do Sasuke dẫn đầu.|r"),
340: ("|cff80ffffSasuke and Orochimaru together.|r", "|cff80ffffBộ đôi Sasuke và Orochimaru.|r"),
341: ("|cff80ffffPain, Konan and Nagato together.|r", "|cff80ffffBộ ba Pain, Konan và Nagato.|r"),
342: ("|cff80ffffThe guardian duo of Pain and Konan.|r", "|cff80ffffBộ đôi hộ vệ Pain và Konan.|r"),
343: ("|cff80ffffGuy and Kisame together.|r", "|cff80ffffBộ đôi Guy và Kisame.|r"),
344: ("|cff80ffffKakashi and Guy together.|r", "|cff80ffffBộ đôi Kakashi và Guy.|r"),
345: ("|cff80ffffKimimaro and Jugo together.|r", "|cff80ffffBộ đôi Kimimaro và Jugo.|r"),
346: ("|cff80ffffOrochimaru, Anko and Kabuto together.|r|cffc0c0c0", "|cff80ffffBộ ba Orochimaru, Anko và Kabuto.|r|cffc0c0c0"),
347: ("|cff80ffffOrochimaru and Kabuto together.|r|cffc0c0c0", "|cff80ffffBộ đôi Orochimaru và Kabuto.|r|cffc0c0c0"),
348: ("|cff80ffffThe power of the Uchiha.|r", "|cff80ffffSức mạnh của Uchiha.|r"),
349: ("|cff80ffffMax level reached", "|cff80ffffĐã đạt cấp tối đa"),
350: ("|cff80ffffMax level reached|r", "|cff80ffffĐã đạt cấp tối đa|r"),
351: ("|cff80ffffThe bond between Obito and Kakashi.|r", "|cff80ffffSự gắn kết giữa Obito và Kakashi.|r"),
352: ("|cff80ffffThe power of the Kage.|r", "|cff80ffffSức mạnh của các Kage.|r"),
353: ("|cff80ffffSkill level increases at hero level {0}", "|cff80ffffCấp kỹ năng tăng khi nhân vật đạt cấp {0}"),
354: ("|cff80ffffSkill level increases at hero level {0}|r|cffff3333", "|cff80ffffCấp kỹ năng tăng khi nhân vật đạt cấp {0}|r|cffff3333"),
355: ("|cff80ffffMadara and Obito together.|r", "|cff80ffffBộ đôi Madara và Obito.|r"),
356: ("|cff80ffffHiruzen and Danzo together.|r", "|cff80ffffBộ đôi Hiruzen và Danzo.|r"),
357: ("|cff80ffffBoth foe and friend: the power of Hashirama and Madara|r", "|cff80ffffVừa là thù vừa là bạn, sức mạnh của Hashirama và Madara|r"),
358: ("|cff80ffffThe power of the Akatsuki.|r", "|cff80ffffSức mạnh của Akatsuki.|r"),
359: ("|cff80ffffLegendary Sannin|r", "|cff80ffffTam Nhẫn Konoha|r"),
360: ("|cff80ffffThe bond between the brothers Hashirama and Tobirama.|r", "|cff80ffffSự gắn kết huynh đệ giữa Hashirama và Tobirama.|r"),
361: ("|cff80ffffWherever leaves dance, the fire burns on. Its light will keep illuminating the village and make new leaves bud.|r", "|cff80ffffNơi lá bay, lửa vẫn cháy mãi. Ánh lửa sẽ tiếp tục soi sáng ngôi làng và giúp những chiếc lá mới đâm chồi.|r"),
362: ("|cff80ffffSuigetsu and Zabuza.|r", "|cff80ffffSuigetsu và Zabuza.|r"),
363: ("|cff80ffffMinato and Naruto together.|r|cffc0c0c0", "|cff80ffffBộ đôi Minato và Naruto.|r|cffc0c0c0"),
364: ("|cff80ffffInherits {0}% of the big slug's damage, takes {1}% damage|r", "|cff80ffffKế thừa {0}% sát thương của sên lớn, chịu {1}% sát thương|r"),
365: ("|cff80ffffSpeeds up Gold Income for teammates.|r", "|cff80ffffTăng tốc Thu nhập Vàng cho đồng đội.|r"),
366: ("|cff80ffffThe squad brought to the war by Reanimation Jutsu.|r", "|cff80ffffĐội quân được Uế Thổ Chuyển Sinh đưa vào chiến tranh.|r"),
367: ("|cff80ffffSuch is the fate of a ninja: Zabuza and Haku|r|cffc0c0c0", "|cff80ffffĐó là định mệnh của ninja, Zabuza và Haku|r|cffc0c0c0"),
368: ("|cff80ffffThe artistic philosophy of Deidara and Sasori.|r", "|cff80ffffQuan niệm nghệ thuật của Deidara và Sasori.|r"),
369: ("|cff80ffffThe dark era of the Hidden Mist.|r|cffc0c0c0", "|cff80ffffThời kỳ đen tối của Làng Sương Mù.|r|cffc0c0c0"),
370: ("|cff80ffffThe Immortal Duo of Hidan and Kakuzu.|r", "|cff80ffffBộ Đôi Bất Tử Hidan và Kakuzu.|r"),
371: ("|cff80ffffThe bond between Naruto and Sasuke.|r", "|cff80ffffSự gắn kết giữa Naruto và Sasuke.|r"),
372: ("|cff80ffffThe powerful duo of Itachi and Kisame.|r", "|cff80ffffBộ đôi hùng mạnh Itachi và Kisame.|r"),
373: ("|cff80ffffThe bond between the brothers Itachi and Sasuke.|r", "|cff80ffffSự gắn kết huynh đệ giữa Itachi và Sasuke.|r"),
374: ("|cff80ffffItachi and Shisui together.|r", "|cff80ffffBộ đôi Itachi và Shisui.|r"),
375: ("|cffc0c0c0-{0}% chance to reduce damage taken by {1}%", "|cffc0c0c0-{0}% tỉ lệ giảm {1}% sát thương nhận vào"),
376: ("|cffc0c0c0-+{0} Tech", "|cffc0c0c0-+{0} Kỹ"),
377: ("|cffc0c0c0-Negates {0}% of damage taken", "|cffc0c0c0-Triệt tiêu {0}% sát thương nhận vào"),
378: ("|cffc0c0c0-Negates {0}% ninjutsu and physical damage", "|cffc0c0c0-Triệt tiêu {0}% sát thương nhẫn thuật và vật lý"),
379: ("|cffc0c0c0-Negates {0}% of damage taken", "|cffc0c0c0-Triệt tiêu {0}% sát thương nhận vào"),
380: ("|cffc0c0c0-+{0}% damage output", "|cffc0c0c0-+{0}% sát thương gây ra"),
381: ("|cffc0c0c0-+{0}% damage output|r", "|cffc0c0c0-+{0}% sát thương gây ra|r"),
382: ("|cffc0c0c0-+{0}% skill damage|r", "|cffc0c0c0-+{0}% sát thương kỹ năng|r"),
383: ("|cffc0c0c0-+{0}% attack damage", "|cffc0c0c0-+{0}% sát thương đánh"),
384: ("|cffc0c0c0-+{0}% attack and move speed", "|cffc0c0c0-+{0}% tốc độ đánh và di chuyển"),
385: ("|cffc0c0c0-+{0}% attack speed", "|cffc0c0c0-+{0}% tốc độ đánh"),
386: ("|cffc0c0c0-+{0} HP regen per second", "|cffc0c0c0-+{0} hồi máu mỗi giây"),
387: ("|cffc0c0c0-+{0} HP regen per second and +{1}% Chakra regen", "|cffc0c0c0-+{0} hồi máu mỗi giây và +{1}% tốc độ hồi Chakra"),
388: ("|cffc0c0c0-Physical attacks have a {0}% chance to deal (All Stats*{1}) physical damage", "|cffc0c0c0-Đòn đánh vật lý có {0}% tỉ lệ gây (Toàn thuộc tính*{1}) sát thương vật lý"),
389: ("|cffc0c0c0-Physical attacks never miss", "|cffc0c0c0-Đòn đánh vật lý không bao giờ trượt"),
390: ("|cffc0c0c0-Teammates' Gold Income +{0}%", "|cffc0c0c0-Thu nhập Vàng của đồng đội +{0}%"),
391: ("|cffc0c0c0-Extra +{0} All Stats", "|cffc0c0c0-Thêm +{0} Toàn thuộc tính"),
392: ("|cffc0c0c0-Extra +{0} All Stats (increases every {1} levels)", "|cffc0c0c0-Thêm +{0} Toàn thuộc tính (tăng mỗi {1} cấp)"),
393: ("|cffff2d2dAbsorbed the power of the God Tree and its Fruit, gaining vast Chakra and tremendous vitality|r|cffccffff", "|cffff2d2dHấp thụ sức mạnh của Thần Thụ và Trái cây, nhận lượng Chakra khổng lồ và sinh lực siêu mạnh|r|cffccffff"),
394: ("|cffff3333 ninjutsu damage|r", "|cffff3333 sát thương nhẫn thuật|r"),
395: ("|cffff3333Only one player-summoned Statue can exist|r", "|cffff3333Chỉ tồn tại một Ma Tượng do người chơi triệu hồi|r"),
396: ("|cffff3333{0}% chance to deal {1}~{2}*Tech damage to normal units or {3}~{4}*Tech damage to heroes|r", "|cffff3333{0}% tỉ lệ gây {1}~{2}*Kỹ sát thương lên đơn vị thường hoặc {3}~{4}*Kỹ sát thương lên anh hùng|r"),
397: ("|cffff3333Negates {0} physical damage", "|cffff3333Triệt tiêu {0} sát thương vật lý"),
398: ("|cffff3333Magic attack, magic damage, ineffective vs spell immunity", "|cffff3333Tấn công phép, sát thương phép, vô hiệu với miễn phép"),
399: ("|cffff4444Values in brackets are maximums|r", "|cffff4444Trong ngoặc là giá trị tối đa|r"),
400: ("|cffff8040Effect 3:|r|cffffaf60Regenerates Chakra at {0}% speed|r", "|cffff8040Hiệu ứng 3:|r|cffffaf60Hồi Chakra với tốc độ {0}%|r"),
401: ("|cffff8040Effect 2:|r|cffffaf60Attacks have a {0}% chance to deal an extra {1}*Tech damage|r(|cffff3333ninjutsu damage|r)", "|cffff8040Hiệu ứng 2:|r|cffffaf60Đòn đánh có {0}% tỉ lệ gây thêm {1}*Kỹ sát thương|r(|cffff3333sát thương nhẫn thuật|r)"),
402: ("|cffffcc00Deals {0} damage to summoned units.|r", "|cffffcc00Gây {0} sát thương lên đơn vị triệu hồi.|r"),
403: ("|r|cff00ffffClone Stats:|rDeals {0}% damage, takes {1}x damage", "|r|cff00ffffThuộc tính phân thân:|rGây {0}% sát thương, nhận {1} lần sát thương"),
})
for i, v in zip(range(404,410), ['100','1000','300','50','500','5000']):
    C[i] = lv('Attack Damage:', 'Sát thương đánh:', v, pre='|r')
C.update({
410: ("|r|cff00ffffEffect 1:|r+{0} HP regen, reduces physical damage taken by {1}% and magic damage by {2}%, negates {3}% of damage taken, +{4}% damage output", "|r|cff00ffffHiệu ứng 1:|r+{0} hồi máu, giảm {1}% sát thương vật lý và {2}% sát thương phép nhận vào, triệt tiêu {3}% sát thương nhận vào, +{4}% sát thương gây ra"),
411: ("|r|cff00ffffEffect 2:|rWhen attacked, {0}% chance to release Poison Mist dealing {2}*Jutsu damage to enemies within {1} range (|cffff3333ninjutsu damage|r)", "|r|cff00ffffHiệu ứng 2:|rKhi bị tấn công có {0}% tỉ lệ phóng Sương độc gây {2}*Thuật sát thương lên kẻ địch trong phạm vi {1} (|cffff3333sát thương nhẫn thuật|r)"),
412: ("|r|cff00ffffEffect:|rDamaging a target has a {0}% chance to deal ({1}*skill level+{2}*Jutsu) damage (|cffff3333ninjutsu damage|r), reducing its damage dealt by {3}% and adding {4}% miss chance for {5} sec.", "|r|cff00ffffHiệu ứng:|rGây sát thương lên mục tiêu có {0}% tỉ lệ gây ({1}*cấp kỹ năng+{2}*Thuật) sát thương (|cffff3333sát thương nhẫn thuật|r), giảm {3}% sát thương gây ra và thêm {4}% tỉ lệ đánh trượt của mục tiêu trong {5} giây."),
413: ("|r|cff00ffffCast Type:|rSelf  |cffff3333chaos damage|r", "|r|cff00ffffLoại thi triển:|rBản thân  |cffff3333sát thương hỗn loạn|r"),
414: ("|r|cff00ffffCast Range:|r1000", "|r|cff00ffffTầm thi triển:|r1000"),
415: ("|r|cff00ffffCast Range:|r900", "|r|cff00ffffTầm thi triển:|r900"),
})
for i, v in zip([416,417,418], ['3000','6000','9000']):
    C[i] = lv('HP Bonus:', 'Cộng Máu:', v, pre='|r')
for i, v in zip(range(419,429), ['100','150','200','250','300','350','400','450','50','500']):
    C[i] = lv('White Zetsu Damage:', 'Sát thương Zetsu Trắng:', v, pre='|r')
C.update({
429: ("|r|cff80ffffMax level reached|r", "|r|cff80ffffĐã đạt cấp tối đa|r"),
430: ("|r+{0} HP regen, reduces physical damage taken by {1}% and magic damage by {2}%", "|r+{0} hồi máu, giảm {1}% sát thương vật lý và {2}% sát thương phép nhận vào"),
431: ("Spits out a huge mass of water, instantly engulfing enemies.", "Phun ra một lượng nước lớn, lập tức nhấn chìm kẻ địch."),
432: ("A powerful shockwave that deals {0} damage to enemies in a line.", "Một luồng sóng chấn động mạnh gây {0} sát thương lên kẻ địch trên đường thẳng."),
433: ("Grants nearby allies {0} bonus armor.", "Cho đồng minh xung quanh thêm {0} giáp."),
434: ("Also reveals invisible units.", "Cũng phát hiện được đơn vị tàng hình."),
435: ("Swordsmanship widely used in Kumogakure.", "Kiếm thuật phổ biến ở Làng Mây."),
436: ("Swap items in storage.", "Trao đổi vật phẩm trong kho."),
437: ("Summons {0} Skeleton Warriors from a corpse.", "Triệu hồi {0} Chiến binh xương từ một xác chết."),
438: ("Roots burst from the ground, immobilizing the target for {0} sec and dealing {1} damage per second.", "Rễ cây trồi lên từ mặt đất khiến mục tiêu bất động trong {0} giây, gây {1} sát thương mỗi giây."),
439: ("Fires a laser cannon from the mechanical arm.", "Bắn pháo laser từ cánh tay máy."),
440: ("Spits corrosive fluid from the slug's mouth that dissolves anything it hits. Extremely potent, one of the slug's rare offensive jutsu.|cffff3333", "Phun dịch ăn mòn từ miệng sên, trúng đâu tan chảy đó, uy lực cực mạnh, là một trong số ít thuật tấn công của sên.|cffff3333"),
441: ("A spinning back kick delivered with astonishing speed and power.|cffff3333", "Cú đá xoay người ra sau với tốc độ và sức mạnh kinh người.|cffff3333"),
442: ("Stomps with its full body weight.", "Dậm mạnh bằng toàn bộ sức nặng cơ thể."),
443: ("Any one of-", "Một món bất kỳ-"),
444: ("Sends a chosen item to the player's hero", "Chuyển một vật phẩm chỉ định cho anh hùng của người chơi"),
445: ("Damage: {0}", "Sát thương: {0}"),
446: ("A small scouter worn over the left eye that quickly records enemies and makes judgments!", "Kính quan sát nhỏ đeo ở mắt trái, nhanh chóng ghi nhận kẻ địch và đưa ra phán đoán!"),
447: ("Increases damage against buildings by", "Tăng sát thương lên công trình thêm"),
448: ("Increases damage against buildings by {0}x.", "Tăng sát thương lên công trình thêm {0} lần."),
449: ("Gives a {0}% chance for an attack to deal {1} bonus damage and briefly stun the target.", "{0}% tỉ lệ khiến đòn đánh gây thêm {1} sát thương và làm choáng đối thủ trong chốc lát."),
450: ("Gives damage dealt a chance to be increased.", "Sát thương gây ra có tỉ lệ được tăng."),
451: ("Uses the power of the Six Paths to create three Shadow Clones.", "Dùng sức mạnh Lục Đạo tạo ra ba Ảnh Phân Thân."),
452: ("Quickly wraps oneself in Iron Sand, forming an absolute defense!|cffff3333", "Dùng sa thiết nhanh chóng bao bọc bản thân, tạo thành phòng ngự tuyệt đối!|cffff3333"),
453: ("Attacks with poison-laced steel wires, combined with the spiral blade at the back of the waist", "Dùng dây thép tẩm kịch độc, phối hợp với lưỡi xoắn ở thắt lưng sau để tấn công"),
454: ("Uses the vast Chakra stored in the Yin Seal to boost Taijutsu and Monstrous Strength.", "Dùng lượng Chakra lớn tích trữ trong Âm Phong Ấn để tăng sức mạnh Thể thuật và Quái Lực."),
455: ("Unleashes a fierce Chidori with Susanoo, piercing enemies in a line.", "Dùng Susanoo phóng Chidori mãnh liệt, xuyên qua kẻ địch trên đường thẳng."),
456: ("Turns the target unit invisible, but it is revealed once it attacks or casts a spell.", "Khiến mục tiêu tàng hình, nhưng sẽ lộ diện khi tấn công hoặc dùng phép."),
457: ("Covers the target in a layer of frost that adds {0} armor and slows melee attackers for {1} sec.", "Phủ lên mục tiêu một lớp băng giá bảo vệ, tăng {0} giáp và làm chậm kẻ địch đánh cận chiến vào nó trong {1} giây."),
458: ("Forms Iron Sand into cones to attack.|cffff3333", "Biến sa thiết thành mũi chùy sa thiết để tấn công.|cffff3333"),
459: ("Repairs buildings and mechanical units at a resource cost.", "Sửa chữa công trình và đơn vị máy móc, tiêu hao tài nguyên."),
460: ("Asura Attack(|cffffcc00Q|r) - ", "Tu La Công(|cffffcc00Q|r) - "),
461: ("Stop Draining", "Dừng tiêu hao"),
462: ("Immune to most damage", "Miễn nhiễm phần lớn sát thương"),
463: ("Invades the target's body", "Xâm nhập vào cơ thể mục tiêu"),
464: ("All Stats +{0}", "Toàn thuộc tính +{0}"),
465: ("The ultimate secret of the Eight Gates: burning life itself, red steam takes a dragon's shape and delivers a lethal kick at a speed that warps space.|cffff3333", "Áo nghĩa tối thượng của Bát Môn Độn Giáp, lấy sinh mệnh làm cái giá, hơi nước đỏ hóa thành hình rồng, tung cú đá chí mạng với tốc độ đủ bẻ cong không gian.|cffff3333"),
466: ("Reduces ninjutsu damage taken by {0}%", "Giảm {0}% sát thương nhẫn thuật nhận vào"),
467: ("Reduces physical damage taken by {0}% and ninjutsu damage by {1}%.", "Giảm {0}% sát thương vật lý và {1}% sát thương nhẫn thuật nhận vào."),
468: ("Reduces physical damage taken by {0}% and ninjutsu damage by {1}%, +{2} HP regen.", "Giảm {0}% sát thương vật lý và {1}% sát thương nhẫn thuật nhận vào, +{2} hồi máu."),
469: ("Reduces physical damage taken by {0}% and all damage taken by {1}%.", "Giảm {0}% sát thương vật lý và {1}% sát thương nhận vào."),
})
