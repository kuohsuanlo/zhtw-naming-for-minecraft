# 【附魔/效果/屬性/藥水】命名與文案參考

> 語料範圍:`attribute.modifier.*`(9 條)、`attribute.name.*`(74 條)、`effect.*`(42 條)、`enchantment.level.*`(10 條)、`enchantment.minecraft.*`(44 條)、`potion.*`(8 條),共 187 條;另跨域引用 `item.minecraft.potion.effect.*`、`item.minecraft.tipped_arrow.effect.*`、`container.enchant.*` 佐證。

## 命名鐵則

1. **附魔名走「二~四字意譯」,幾乎不音譯、不加「附魔」二字。**二字如 `enchantment.minecraft.sharpness`「鋒利」、`enchantment.minecraft.mending`「修補」;四字如 `enchantment.minecraft.depth_strider`「深海漫遊」。超過四字的只有五字的 `enchantment.minecraft.projectile_protection`「投射物保護」與 `enchantment.minecraft.luck_of_the_sea`「海洋的祝福」。自製附魔照這個節奏取名,別堆形容詞。
2. **效果名更短:多為二字動詞性詞,狀態感重於名詞感。**`effect.minecraft.speed`「加速」、`effect.minecraft.slowness`「緩速」、`effect.minecraft.wither`「凋零」、`effect.minecraft.glowing`「發光」。三字以上通常是複合概念:`effect.minecraft.mining_fatigue`「挖掘疲勞」、`effect.minecraft.hero_of_the_village`「村莊英雄」。
3. **正負效果成對命名,對仗工整。**「加速/緩速」(`effect.minecraft.speed`/`effect.minecraft.slowness`)、「幸運/霉運」(`effect.minecraft.luck`/`effect.minecraft.unluck`)、「立即治療/立即傷害」(`effect.minecraft.instant_health`/`effect.minecraft.instant_damage`)、「挖掘加速/挖掘疲勞」(`effect.minecraft.haste`/`effect.minecraft.mining_fatigue`)。自製正負 buff 務必先想好對仗的另一半。
4. **文言味點到為止,靠「之」字與雅詞,不靠成語。**`enchantment.minecraft.silk_touch`「絲綢之觸」、`enchantment.minecraft.luck_of_the_sea`「海洋的祝福」、`effect.minecraft.bad_omen`「不祥之兆」、`effect.minecraft.breath_of_the_nautilus`「鸚鵡螺之息」。新詞如 `effect.minecraft.wind_charged`「蘊風」、`effect.minecraft.oozing`「滲漿」也是二字雅詞路線。
5. **詛咒是後綴系統:〈效果〉+詛咒。**`enchantment.minecraft.binding_curse`「綁定詛咒」、`enchantment.minecraft.vanishing_curse`「消失詛咒」。不寫「被詛咒的」「詛咒之」。
6. **剋星是後綴系統:〈目標〉+剋星。**`enchantment.minecraft.bane_of_arthropods`「節肢剋星」、`enchantment.minecraft.smite`「不死剋星」(不死=不死族,不是「亡靈」)。
7. **屬性(attribute)是純名詞短語,不帶動詞尾、不帶「的」。**`attribute.name.attack_damage`「攻擊傷害」、`attribute.name.safe_fall_distance`「安全摔落高度」。抗性一律「抗」前綴:`attribute.name.knockback_resistance`「抗擊退」、`attribute.name.explosion_knockback_resistance`「抗爆炸擊退」、`effect.minecraft.fire_resistance`「抗火」。
8. **生命值用「最高」,其他上限用「最大」。**`attribute.name.max_health`「最高生命值」,但 `attribute.name.max_absorption`「最大傷害吸收值」、`attribute.name.step_height`「最大行走高度」。且一律「生命值」,不寫「血量」(語料零出現)。
9. **等級一律羅馬數字,無「等級」字樣。**`enchantment.level.5`「V」;藥水強化版同樣:`potion.potency.1`「II」。UI 才寫中文等級:`container.enchant.level.requirement`「等級需求：%s」。
10. **range 譯法分流:互動類=距離,AI 感知類=範圍。**`attribute.name.block_interaction_range`「方塊互動距離」、`attribute.name.camera_distance`「鏡頭距離」;但 `attribute.name.follow_range`「生物追蹤範圍」、`attribute.name.tempt_range`「生物引誘範圍」。
11. **同一英文概念在不同域可有不同定名,別強行統一。**respiration 附魔是「水中呼吸」(`enchantment.minecraft.respiration`),water_breathing 效果是「水下呼吸」(`effect.minecraft.water_breathing`);sweeping 附魔「橫掃之刃」(`enchantment.minecraft.sweeping_edge`)、attribute 則是「橫掃傷害率」(`attribute.name.sweeping_damage_ratio`)。引用時先確認是哪個域。

## 構詞模式

### 藥水品項:〈型態前綴〉+〈效果〉+藥水
前綴直接黏在前面,不加「的」。普通版無前綴。
- `item.minecraft.potion.effect.poison`「劇毒藥水」
- `item.minecraft.splash_potion.effect.strength`「飛濺力量藥水」
- `item.minecraft.lingering_potion.effect.night_vision`「滯留夜視藥水」
- 例外:水瓶不是藥水——`item.minecraft.potion.effect.water`「水瓶」、`item.minecraft.splash_potion.effect.water`「飛濺水瓶」

### 藥水箭:〈效果〉+之箭
- `item.minecraft.tipped_arrow.effect.swiftness`「迅捷之箭」
- `item.minecraft.tipped_arrow.effect.turtle_master`「龜仙之箭」
- 泛稱是 `item.minecraft.tipped_arrow`「藥水箭」(無「之」)

### 藥水名≠效果名:藥水域有自己的一套短詞
- swiftness 藥水「迅捷藥水」↔ speed 效果「加速」(`item.minecraft.potion.effect.swiftness`/`effect.minecraft.speed`)
- leaping 藥水「跳躍藥水」↔ jump_boost 效果「跳躍提升」(`item.minecraft.potion.effect.leaping`/`effect.minecraft.jump_boost`)
- healing 藥水「治療藥水」↔ instant_health 效果「立即治療」(`item.minecraft.potion.effect.healing`/`effect.minecraft.instant_health`)
- 基底藥水:`item.minecraft.potion.effect.awkward`「基礎藥水」、`item.minecraft.potion.effect.mundane`「平凡藥水」、`item.minecraft.potion.effect.thick`「黏稠藥水」

### 保護家族:〈傷害源〉+保護
- `enchantment.minecraft.protection`「保護」
- `enchantment.minecraft.fire_protection`「火焰保護」
- `enchantment.minecraft.blast_protection`「爆炸保護」
- `enchantment.minecraft.projectile_protection`「投射物保護」

### 之兆家族:〈事件〉+之兆
- `effect.minecraft.bad_omen`「不祥之兆」
- `effect.minecraft.raid_omen`「突襲之兆」
- `effect.minecraft.trial_omen`「試煉之兆」

### 行者/漫遊系:〈環境〉+行者/漫遊/疾走
- `enchantment.minecraft.frost_walker`「冰霜行者」
- `enchantment.minecraft.depth_strider`「深海漫遊」
- `enchantment.minecraft.soul_speed`「靈魂疾走」
- `enchantment.minecraft.swift_sneak`「迅捷潛行」

### 屬性修飾語:〈環境/條件〉前置,不加介詞
- `attribute.name.water_movement_efficiency`「水中移動效率」
- `attribute.name.submerged_mining_speed`「水中挖掘速度」
- `attribute.name.sneaking_speed`「潛行速度」
- `attribute.name.fall_damage_multiplier`「摔落傷害倍率」(multiplier=倍率;modifier=修正係數,見 `attribute.name.friction_modifier`「摩擦力修正係數」)

### 屬性數值格式(自製道具 lore 可直接仿)
- `attribute.modifier.plus.0`「+%s %s」/ `attribute.modifier.take.0`「-%s %s」/ 百分比版「+%s%% %s」
- 藥水標示:`potion.withAmplifier`「%s %s」(名稱+羅馬數字)、`potion.withDuration`「%s (%s)」(名稱+時長)、`effect.duration.infinite`「∞」

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
|---|---|---|
| `enchantment.minecraft.sharpness` | 鋒利 | 非「鋒利度」;二字收斂典型 |
| `enchantment.minecraft.smite` | 不死剋星 | 不死族;絕非「亡靈殺手」 |
| `enchantment.minecraft.bane_of_arthropods` | 節肢剋星 | 「剋星」後綴;剋用「剋」不用「克」 |
| `enchantment.minecraft.fire_aspect` | 燃燒 | 劍附魔;非「火焰附加」 |
| `enchantment.minecraft.flame` | 火焰 | 弓附魔;與燃燒(fire_aspect)分開 |
| `enchantment.minecraft.knockback` | 擊退 | 與屬性 `attribute.name.attack_knockback`「擊退」同詞 |
| `enchantment.minecraft.punch` | 衝擊 | 弓版擊退,另取名 |
| `enchantment.minecraft.looting` | 掠奪 | 非「搶奪」 |
| `enchantment.minecraft.fortune` | 幸運 | 與效果 `effect.minecraft.luck`「幸運」撞名,靠語境分 |
| `enchantment.minecraft.silk_touch` | 絲綢之觸 | 非「精準採集」 |
| `enchantment.minecraft.unbreaking` | 耐久 | 非「耐久度」「不毀」 |
| `enchantment.minecraft.mending` | 修補 | 非「經驗修補」 |
| `enchantment.minecraft.efficiency` | 效率 | 與屬性 `attribute.name.mining_efficiency`「挖掘效率」相呼應 |
| `enchantment.minecraft.aqua_affinity` | 親水性 | 非「水下速掘」;「性」尾罕例 |
| `enchantment.minecraft.respiration` | 水中呼吸 | 附魔用「水中」;效果用「水下」,見下列 |
| `effect.minecraft.water_breathing` | 水下呼吸 | 與上條刻意不同,勿互抄 |
| `enchantment.minecraft.feather_falling` | 輕盈 | 非「摔落保護」;意譯到只剩神韻 |
| `enchantment.minecraft.thorns` | 尖刺 | 非「荊棘」;字幕 `subtitles.enchant.thorns.hit`「尖刺刺傷聲」 |
| `enchantment.minecraft.depth_strider` | 深海漫遊 | 非「深海探索者」 |
| `enchantment.minecraft.frost_walker` | 冰霜行者 | 「行者」後綴可衍生 |
| `enchantment.minecraft.soul_speed` | 靈魂疾走 | 非「靈魂疾行」 |
| `enchantment.minecraft.swift_sneak` | 迅捷潛行 | 「迅捷」=swift 的固定譯 |
| `enchantment.minecraft.channeling` | 喚雷 | 非「引雷」;動詞+名詞二字擬招式 |
| `enchantment.minecraft.riptide` | 波濤 | 非「激流」 |
| `enchantment.minecraft.impaling` | 魚叉 | 非「穿刺」;以武器意象命名 |
| `enchantment.minecraft.loyalty` | 忠誠 | 三叉戟回手 |
| `enchantment.minecraft.multishot` | 分裂箭矢 | 非「多重射擊」 |
| `enchantment.minecraft.piercing` | 貫穿 | 弩;與魚叉(impaling)勿混 |
| `enchantment.minecraft.quick_charge` | 快速上弦 | 非「快速裝填」;弩用「上弦」 |
| `enchantment.minecraft.power` | 強力 | 弓;效果 strength 才是「力量」 |
| `effect.minecraft.strength` | 力量 | 與上條分工 |
| `enchantment.minecraft.infinity` | 無限 | |
| `enchantment.minecraft.lure` | 魚餌 | 釣竿;名詞命名 |
| `enchantment.minecraft.luck_of_the_sea` | 海洋的祝福 | 「的」字罕例;與「海靈祝福」呼應 |
| `enchantment.minecraft.sweeping_edge` | 橫掃之刃 | `enchantment.minecraft.sweeping` 同文 |
| `enchantment.minecraft.density` | 緻密 | 重錘;非「密度」 |
| `enchantment.minecraft.breach` | 破甲 | 重錘 |
| `enchantment.minecraft.wind_burst` | 風爆 | 重錘;二字爆發感 |
| `enchantment.minecraft.lunge` | 突刺 | 新附魔 |
| `enchantment.minecraft.binding_curse` | 綁定詛咒 | 詛咒後綴模板 |
| `enchantment.minecraft.vanishing_curse` | 消失詛咒 | 同上 |
| `effect.minecraft.haste` | 挖掘加速 | 非「急迫」 |
| `effect.minecraft.mining_fatigue` | 挖掘疲勞 | 與挖掘加速對仗 |
| `effect.minecraft.regeneration` | 回復 | 非「生命恢復」「再生」 |
| `effect.minecraft.instant_health` | 立即治療 | 非「瞬間治療」 |
| `effect.minecraft.instant_damage` | 立即傷害 | 非「瞬間傷害」 |
| `effect.minecraft.nausea` | 噁心 | 非「反胃」 |
| `effect.minecraft.poison` | 劇毒 | 非「中毒」 |
| `effect.minecraft.slowness` | 緩速 | 非「緩慢」 |
| `effect.minecraft.slow_falling` | 緩降 | 「緩」字族:緩速/緩降 |
| `effect.minecraft.levitation` | 懸浮 | 效果名;敘述句才用「飄浮」動詞 |
| `effect.minecraft.invisibility` | 隱形 | 效果名;UI 敘述另有「隱身的隊友」 |
| `effect.minecraft.glowing` | 發光 | |
| `effect.minecraft.darkness` | 黑暗 | 與失明(blindness)分開 |
| `effect.minecraft.blindness` | 失明 | |
| `effect.minecraft.night_vision` | 夜視 | |
| `effect.minecraft.saturation` | 飽食 | 非「飽和」 |
| `effect.minecraft.hunger` | 飢餓 | 用「飢」不用「饑」 |
| `effect.minecraft.absorption` | 吸收 | 屬性版 `attribute.name.max_absorption`「最大傷害吸收值」 |
| `effect.minecraft.health_boost` | 生命值提升 | boost=提升;同 `effect.minecraft.jump_boost`「跳躍提升」 |
| `effect.minecraft.resistance` | 抗性 | 泛抗性;特定抗性用「抗X」 |
| `effect.minecraft.fire_resistance` | 抗火 | 藥水版 `item.minecraft.potion.effect.fire_resistance`「抗火藥水」 |
| `effect.minecraft.conduit_power` | 海靈祝福 | 非「潮湧能量」;conduit=海靈核心系 |
| `effect.minecraft.dolphins_grace` | 海豚悠游 | 非「海豚的恩惠」 |
| `effect.minecraft.wither` | 凋零 | 效果與 boss 同詞根 |
| `effect.minecraft.weakness` | 虛弱 | |
| `effect.minecraft.unluck` | 霉運 | 幸運的反面;非「厄運」 |
| `effect.minecraft.bad_omen` | 不祥之兆 | 之兆家族 |
| `effect.minecraft.infested` | 蛀蝕 | 蠹魚系新效果 |
| `effect.minecraft.oozing` | 滲漿 | 史萊姆系新效果 |
| `effect.minecraft.weaving` | 結網 | 蜘蛛網系新效果 |
| `effect.minecraft.wind_charged` | 蘊風 | 風彈系新效果;「蘊」字雅譯 |
| `effect.minecraft.breath_of_the_nautilus` | 鸚鵡螺之息 | 「之息」可衍生 |
| `effect.minecraft.hero_of_the_village` | 村莊英雄 | of 結構直接倒裝,不加「的」 |
| `effect.none` | 無效果 | UI 空狀態 |
| `attribute.name.armor` | 盔甲 | 非「護甲」 |
| `attribute.name.armor_toughness` | 盔甲強度 | 非「盔甲韌性」 |
| `attribute.name.max_health` | 最高生命值 | 「最高」非「最大」;禁「血量」 |
| `attribute.name.movement_speed` | 速度 | 素樸;flying_speed 才展開為「飛行速度」 |
| `attribute.name.knockback_resistance` | 抗擊退 | 「抗」前綴模板 |
| `attribute.name.luck` | 幸運 | 屬性/效果/附魔三域同詞 |
| `attribute.name.jump_strength` | 跳躍力 | 馬版 `attribute.name.horse.jump_strength`「馬跳躍力」 |
| `attribute.name.scale` | 大小 | 非「縮放」「體型」 |
| `attribute.name.gravity` | 重力 | |
| `attribute.name.oxygen_bonus` | 額外氧氣 | bonus=額外 |
| `attribute.name.step_height` | 最大行走高度 | step=行走高度,非「跨步」 |
| `attribute.name.safe_fall_distance` | 安全摔落高度 | fall=摔落,非「墜落」(死亡訊息域另計) |
| `attribute.name.follow_range` | 生物追蹤範圍 | AI 感知用「範圍」 |
| `attribute.name.tempt_range` | 生物引誘範圍 | 同上 |
| `attribute.name.entity_interaction_range` | 實體互動距離 | 玩家互動用「距離」 |
| `attribute.name.movement_efficiency` | 移動效率 | efficiency=效率 |
| `attribute.name.mining_efficiency` | 挖掘效率 | |
| `attribute.name.sweeping_damage_ratio` | 橫掃傷害率 | ratio=率 |
| `attribute.name.fall_damage_multiplier` | 摔落傷害倍率 | multiplier=倍率 |
| `attribute.name.friction_modifier` | 摩擦力修正係數 | modifier=修正係數 |
| `attribute.name.air_drag_modifier` | 空氣阻力修正係數 | 同上 |
| `attribute.name.bounciness` | 彈性 | |
| `attribute.name.burning_time` | 燃燒時間 | |
| `attribute.name.spawn_reinforcements` | 殭屍增援隊 | 殭屍用「殭」不用「僵」 |
| `attribute.name.waypoint_transmit_range` | 路徑點傳輸距離 | waypoint=路徑點 |
| `item.minecraft.potion.effect.turtle_master` | 龜仙藥水 | 非「神龜藥水」;箭版「龜仙之箭」 |
| `item.minecraft.potion.effect.awkward` | 基礎藥水 | 非「粗製藥水」 |
| `item.minecraft.potion.effect.mundane` | 平凡藥水 | |
| `item.minecraft.potion.effect.thick` | 黏稠藥水 | |
| `item.minecraft.splash_potion` | 飛濺藥水 | 非「噴濺藥水」 |
| `item.minecraft.lingering_potion` | 滯留藥水 | 非「殘留藥水」 |
| `item.minecraft.tipped_arrow` | 藥水箭 | 非「附魔箭」「藥箭」 |
| `container.grindstone_title` | 修復與解除附魔 | 解除附魔=disenchant 的官方說法 |
| `container.enchant.level.requirement` | 等級需求：%s | UI 等級句型;全形冒號 |
| `potion.whenDrank` | 使用時： | 藥水 lore 標頭;全形冒號 |

## 陷阱與對比

以下 ❌ 側皆已 grep 全語料確認不存在(或僅存在於其他語意),✅ 側逐字取自語料。

- ❌ 精準採集 → ✅ 絲綢之觸(`enchantment.minecraft.silk_touch`)
- ❌ 時運 → ✅ 幸運(`enchantment.minecraft.fortune`)
- ❌ 搶奪 → ✅ 掠奪(`enchantment.minecraft.looting`)
- ❌ 亡靈殺手 → ✅ 不死剋星(`enchantment.minecraft.smite`)
- ❌ 節肢殺手 → ✅ 節肢剋星(`enchantment.minecraft.bane_of_arthropods`)
- ❌ 摔落保護 → ✅ 輕盈(`enchantment.minecraft.feather_falling`)
- ❌ 荊棘 → ✅ 尖刺(`enchantment.minecraft.thorns`)
- ❌ 水下速掘 → ✅ 親水性(`enchantment.minecraft.aqua_affinity`)
- ❌ 經驗修補 → ✅ 修補(`enchantment.minecraft.mending`)
- ❌ 引雷 → ✅ 喚雷(`enchantment.minecraft.channeling`)
- ❌ 激流 → ✅ 波濤(`enchantment.minecraft.riptide`)
- ❌ 穿刺(三叉戟)→ ✅ 魚叉(`enchantment.minecraft.impaling`)
- ❌ 多重射擊 → ✅ 分裂箭矢(`enchantment.minecraft.multishot`)
- ❌ 快速裝填 → ✅ 快速上弦(`enchantment.minecraft.quick_charge`)
- ❌ 深海探索者 → ✅ 深海漫遊(`enchantment.minecraft.depth_strider`)
- ❌ 靈魂疾行 → ✅ 靈魂疾走(`enchantment.minecraft.soul_speed`)
- ❌ 急迫 → ✅ 挖掘加速(`effect.minecraft.haste`)
- ❌ 中毒 → ✅ 劇毒(`effect.minecraft.poison`)
- ❌ 緩慢 → ✅ 緩速(`effect.minecraft.slowness`)
- ❌ 反胃 → ✅ 噁心(`effect.minecraft.nausea`)
- ❌ 潮湧能量 → ✅ 海靈祝福(`effect.minecraft.conduit_power`)
- ❌ 海豚的恩惠 → ✅ 海豚悠游(`effect.minecraft.dolphins_grace`)
- ❌ 血量 → ✅ 生命值(`attribute.name.max_health`「最高生命值」)
- ⚠️ 隱身:效果名是「隱形」(`effect.minecraft.invisibility`);「隱身」僅見於隊伍 UI 敘述句(`commands.team.option.seeFriendlyInvisibles.*`「隱身的隊友」)。命名 buff 用「隱形」。
- ⚠️ 飄浮:效果名是「懸浮」(`effect.minecraft.levitation`);「飄浮」僅作敘述動詞(`advancements.end.levitate.description`「利用界伏蚌的攻擊向上飄浮50格」)。命名用「懸浮」,寫劇情句可用「飄浮」。
- ⚠️ 水中/水下:附魔 respiration=「水中呼吸」,效果與藥水 water_breathing=「水下呼吸」——同概念雙定名,引用前先分清是附魔還是效果。

## 衍生模板

1. **附魔詛咒:〈二字負面效果〉詛咒**
   官方:`enchantment.minecraft.binding_curse`「綁定詛咒」
   自創:「漏財詛咒」【示範,非官方】

2. **剋星附魔:〈目標族群二字〉剋星**
   官方:`enchantment.minecraft.bane_of_arthropods`「節肢剋星」
   自創:「深海剋星」【示範,非官方】

3. **保護附魔:〈傷害源〉保護**
   官方:`enchantment.minecraft.blast_protection`「爆炸保護」
   自創:「酸雨保護」【示範,非官方】

4. **自製藥水:〈型態:飛濺/滯留|空〉〈效果二字〉藥水;箭矢版=〈效果二字〉之箭**
   官方:`item.minecraft.splash_potion.effect.weakness`「飛濺虛弱藥水」/`item.minecraft.tipped_arrow.effect.luck`「幸運之箭」
   自創:「飛濺蝕骨藥水」「蝕骨之箭」【示範,非官方】

5. **正負對仗效果:〈語幹〉提升/加速 ↔ 〈語幹〉疲勞/緩速**
   官方:`effect.minecraft.haste`「挖掘加速」↔ `effect.minecraft.mining_fatigue`「挖掘疲勞」
   自創:「鍛造加速」↔「鍛造疲勞」【示範,非官方】

6. **預兆類 debuff:〈事件二字〉之兆**
   官方:`effect.minecraft.trial_omen`「試煉之兆」
   自創:「風暴之兆」【示範,非官方】

7. **道具屬性 lore:+%s〈屬性名詞短語〉/ -%s%%〈屬性名詞短語〉**
   官方:`attribute.modifier.plus.0`「+%s %s」搭 `attribute.name.attack_damage`「攻擊傷害」→「+3 攻擊傷害」
   自創:「+2 輻射抗性」【示範,非官方】

8. **藥水 lore 標頭與時長:「使用時:」+「〈效果〉〈羅馬數字〉 (〈時長〉)」**
   官方:`potion.whenDrank`「使用時：」、`potion.withDuration`「%s (%s)」、`effect.duration.infinite`「∞」
   自創:「使用時： 蝕骨 II (1:30)」【示範,非官方】
