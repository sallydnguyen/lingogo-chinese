# -*- coding: utf-8 -*-
"""Nội dung 200 từ vựng thông dụng + hội thoại cho 12 chủ đề "Gia sư 200 từ".

Mỗi từ: hán tự | pinyin | nghĩa | cách dùng | mẹo nhớ | ví dụ | pinyin ví dụ | nghĩa ví dụ
Mỗi hội thoại: người nói | câu | pinyin | nghĩa
"""

TOPICS = [
    # ------------------------------------------------------------------ CHÀO HỎI
    {
        "id": "304", "title": "问候与礼貌", "sub": "Chào hỏi & lịch sự (1)", "group": "Chào hỏi", "week": 1,
        "words": """
你好|nǐ hǎo|xin chào|Câu chào phổ biến nhất, dùng với mọi người, mọi lúc|你 (bạn) + 好 (tốt): chúc bạn tốt lành|你好，我是小明。|Nǐ hǎo, wǒ shì Xiǎo Míng.|Xin chào, tôi là Tiểu Minh.
您好|nín hǎo|xin chào (kính trọng)|Dùng với người lớn tuổi, thầy cô, khách hàng|您 = 你 + 心 (tim): thêm "tấm lòng" kính trọng|老师，您好！|Lǎoshī, nín hǎo!|Em chào thầy ạ!
大家好|dàjiā hǎo|chào mọi người|Chào cả nhóm, cả lớp, đầu buổi họp|大家 = mọi người, nghe như "đại gia": chào cả nhà|大家好，欢迎来我家。|Dàjiā hǎo, huānyíng lái wǒ jiā.|Chào mọi người, hoan nghênh đến nhà tôi.
早上好|zǎoshang hǎo|chào buổi sáng|Dùng đến khoảng 10 giờ sáng, nói tắt là 早！|早 = sớm, Hán Việt "tảo"|早上好，你吃饭了吗？|Zǎoshang hǎo, nǐ chīfàn le ma?|Chào buổi sáng, bạn ăn cơm chưa?
晚上好|wǎnshang hǎo|chào buổi tối|Chào khi gặp nhau buổi tối, không dùng khi chia tay|晚 = muộn/tối, Hán Việt "vãn"|晚上好，请坐。|Wǎnshang hǎo, qǐng zuò.|Chào buổi tối, mời ngồi.
晚安|wǎn'ān|chúc ngủ ngon|Nói trước khi đi ngủ hoặc chia tay buổi tối|晚 (tối) + 安 (yên): đêm yên ổn|妈妈，晚安！|Māma, wǎn'ān!|Mẹ ơi, chúc mẹ ngủ ngon!
再见|zàijiàn|tạm biệt|Câu chia tay chung nhất|再 = lại, 见 = gặp: "tái kiến" = hẹn gặp lại|老师，再见！|Lǎoshī, zàijiàn!|Em chào thầy ạ!
明天见|míngtiān jiàn|mai gặp lại|Chia tay khi biết chắc ngày mai sẽ gặp|Thay 明天 bằng 下周 (tuần sau) để biến tấu|明天见，晚安。|Míngtiān jiàn, wǎn'ān.|Mai gặp nhé, chúc ngủ ngon.
谢谢|xièxie|cảm ơn|Chữ 谢 thứ hai đọc nhẹ|"tạ tạ": tạ ơn|谢谢你的帮助。|Xièxie nǐ de bāngzhù.|Cảm ơn sự giúp đỡ của bạn.
不客气|bú kèqi|không có gì|Đáp lại lời cảm ơn; 不 đổi thành bú trước thanh 4|不 + 客气 (khách khí): đừng khách sáo|谢谢！——不客气。|Xièxie! — Bú kèqi.|Cảm ơn! — Không có gì.
对不起|duìbuqǐ|xin lỗi|Xin lỗi khi mắc lỗi thật sự|"đối bất khởi": không dám đối mặt vì có lỗi|对不起，我来晚了。|Duìbuqǐ, wǒ lái wǎn le.|Xin lỗi, tôi đến muộn.
没关系|méi guānxi|không sao đâu|Đáp lại lời xin lỗi|没 (không có) + 关系 (quan hệ): chẳng có vấn đề gì|没关系，下次注意。|Méi guānxi, xià cì zhùyì.|Không sao, lần sau chú ý nhé.
请|qǐng|xin mời, làm ơn|Đứng đầu câu để mời hoặc nhờ|"thỉnh": thỉnh mời|请进，请坐。|Qǐng jìn, qǐng zuò.|Mời vào, mời ngồi.
请问|qǐngwèn|xin hỏi|Mở đầu khi hỏi người lạ|请 + 问 = "thỉnh vấn"|请问，现在几点？|Qǐngwèn, xiànzài jǐ diǎn?|Xin hỏi, bây giờ mấy giờ?
欢迎|huānyíng|hoan nghênh, chào mừng|Chào khách đến nhà hoặc cửa hàng|Giống Hán Việt "hoan nghênh"|欢迎来到越南！|Huānyíng láidào Yuènán!|Chào mừng đến Việt Nam!
认识|rènshi|quen biết, làm quen|Chữ shi đọc nhẹ; hay đi với 很高兴|"nhận thức": nhận ra một người|很高兴认识你。|Hěn gāoxìng rènshi nǐ.|Rất vui được làm quen với bạn.
高兴|gāoxìng|vui, vui mừng|Dùng khi gặp mặt hoặc nhận tin vui|高 (cao) + 兴 (hứng): hứng khởi dâng cao|见到你我很高兴。|Jiàndào nǐ wǒ hěn gāoxìng.|Gặp bạn tôi rất vui.
""",
        "dialog": ("Chào hỏi buổi sáng", """
李明|早上好！|Zǎoshang hǎo!|Chào buổi sáng!
王芳|早上好！很高兴认识你。|Zǎoshang hǎo! Hěn gāoxìng rènshi nǐ.|Chào buổi sáng! Rất vui được làm quen với bạn.
李明|我也很高兴。欢迎你！|Wǒ yě hěn gāoxìng. Huānyíng nǐ!|Tôi cũng rất vui. Chào mừng bạn!
王芳|谢谢！|Xièxie!|Cảm ơn!
李明|不客气。再见！|Bú kèqi. Zàijiàn!|Không có gì. Tạm biệt!
王芳|明天见！|Míngtiān jiàn!|Mai gặp lại!
"""),
    },
    {
        "id": "305", "title": "自我介绍", "sub": "Giới thiệu bản thân (2)", "group": "Chào hỏi", "week": 1,
        "words": """
我|wǒ|tôi|Ngôi thứ nhất số ít|Hán Việt "ngã"|我是学生。|Wǒ shì xuésheng.|Tôi là học sinh.
你|nǐ|bạn|Ngôi thứ hai số ít|Có bộ 亻 (người) bên trái|你叫什么名字？|Nǐ jiào shénme míngzi?|Bạn tên là gì?
他|tā|anh ấy|Ngôi thứ ba, chỉ nam|亻 (người) + 也|他是我的朋友。|Tā shì wǒ de péngyou.|Anh ấy là bạn của tôi.
她|tā|cô ấy|Ngôi thứ ba, chỉ nữ|Bộ 女 (nữ) cho biết là phụ nữ|她是我的老师。|Tā shì wǒ de lǎoshī.|Cô ấy là giáo viên của tôi.
我们|wǒmen|chúng tôi, chúng ta|们 là hậu tố chỉ số nhiều|们 = 亻 + 门: nhiều người đứng trước cửa|我们都是学生。|Wǒmen dōu shì xuésheng.|Chúng tôi đều là học sinh.
你们|nǐmen|các bạn|你 + 们 = nhiều người "bạn"|Cùng quy tắc thêm 们|你们好！|Nǐmen hǎo!|Chào các bạn!
叫|jiào|gọi là, tên là|Giới thiệu tên: 我叫 + tên|口 (miệng) bên trái: dùng miệng gọi tên|我叫阿明。|Wǒ jiào Āmíng.|Tôi tên là A Minh.
名字|míngzi|tên|zi đọc nhẹ|Hán Việt "danh tự"|你的名字很好听。|Nǐ de míngzi hěn hǎotīng.|Tên bạn nghe rất hay.
姓|xìng|họ|Giới thiệu: 我姓 + họ; hỏi lịch sự: 您贵姓？|女 (nữ) + 生 (sinh): xưa họ truyền theo người mẹ|我姓阮。|Wǒ xìng Ruǎn.|Tôi họ Nguyễn.
是|shì|là|Nối chủ ngữ với danh từ, không đặt trước tính từ|Hán Việt "thị"|我是越南人。|Wǒ shì Yuènán rén.|Tôi là người Việt Nam.
不是|bú shì|không phải là|Phủ định của 是; 不 đổi thành bú|不 + 是: "bất thị"|我不是老师。|Wǒ bú shì lǎoshī.|Tôi không phải giáo viên.
也|yě|cũng|Đứng trước động từ hoặc tính từ|Hán Việt "dã": 我也是 = tôi cũng là|我也是学生。|Wǒ yě shì xuésheng.|Tôi cũng là học sinh.
朋友|péngyou|bạn bè|you đọc nhẹ|Hán Việt "bằng hữu"|他是我的好朋友。|Tā shì wǒ de hǎo péngyou.|Anh ấy là bạn tốt của tôi.
老师|lǎoshī|giáo viên, thầy cô|Gọi trực tiếp kèm họ: 王老师|Hán Việt "lão sư"|王老师很好。|Wáng lǎoshī hěn hǎo.|Cô Vương rất tốt.
学生|xuésheng|học sinh, sinh viên|sheng đọc nhẹ|Hán Việt "học sinh"|我是大学生。|Wǒ shì dàxuéshēng.|Tôi là sinh viên đại học.
人|rén|người|Ghép quốc tịch: tên nước + 人|Hình người đang đứng, hai chân|你是哪国人？|Nǐ shì nǎ guó rén?|Bạn là người nước nào?
越南人|Yuènán rén|người Việt Nam|Quốc tịch = tên nước + 人|越南 đọc gần giống Hán Việt "Việt Nam"|我是越南人，你呢？|Wǒ shì Yuènán rén, nǐ ne?|Tôi là người Việt Nam, còn bạn?
""",
        "dialog": ("Làm quen lần đầu", """
小明|你好，我叫小明。你叫什么名字？|Nǐ hǎo, wǒ jiào Xiǎo Míng. Nǐ jiào shénme míngzi?|Xin chào, tôi tên Tiểu Minh. Bạn tên là gì?
小红|我叫小红。你是学生吗？|Wǒ jiào Xiǎo Hóng. Nǐ shì xuésheng ma?|Tôi tên Tiểu Hồng. Bạn là học sinh à?
小明|是，我是学生。你呢？|Shì, wǒ shì xuésheng. Nǐ ne?|Vâng, tôi là học sinh. Còn bạn?
小红|我不是学生，我是老师。|Wǒ bú shì xuésheng, wǒ shì lǎoshī.|Tôi không phải học sinh, tôi là giáo viên.
小明|你是越南人吗？|Nǐ shì Yuènán rén ma?|Bạn là người Việt Nam à?
小红|是，我是越南人。你也是吗？|Shì, wǒ shì Yuènán rén. Nǐ yě shì ma?|Vâng, tôi là người Việt Nam. Bạn cũng vậy à?
"""),
    },
    # ------------------------------------------------------------------ ĂN UỐNG
    {
        "id": "306", "title": "食物与饮料", "sub": "Ăn uống: món ăn & đồ uống (1)", "group": "Ăn uống", "week": 2,
        "words": """
吃|chī|ăn|Động từ ăn; 吃饭 = ăn cơm|口 (miệng) + 乞 (xin): miệng xin ăn|我想吃面条。|Wǒ xiǎng chī miàntiáo.|Tôi muốn ăn mì.
喝|hē|uống|喝水、喝茶、喝咖啡|口 (miệng) + 曷: miệng "hớp hớp"|你想喝什么？|Nǐ xiǎng hē shénme?|Bạn muốn uống gì?
饭|fàn|cơm, bữa ăn|吃饭 = ăn cơm, dùng bữa|Bộ 饣 (thực phẩm) + 反: bữa ăn lặp lại mỗi ngày|我们去吃饭吧。|Wǒmen qù chīfàn ba.|Chúng ta đi ăn cơm nhé.
米饭|mǐfàn|cơm trắng|米 = gạo|米 (gạo) + 饭 (cơm)|请给我一碗米饭。|Qǐng gěi wǒ yì wǎn mǐfàn.|Cho tôi một bát cơm.
面条|miàntiáo|mì sợi|牛肉面 = mì bò|面 (bột mì) + 条 (sợi dài)|这家的面条很好吃。|Zhè jiā de miàntiáo hěn hǎochī.|Mì của quán này rất ngon.
菜|cài|món ăn, rau|Vừa là rau vừa là món ăn nói chung|Bộ 艹 (cỏ) trên đầu: nghĩa gốc là rau|这个菜很辣。|Zhège cài hěn là.|Món này rất cay.
肉|ròu|thịt|猪肉 thịt heo, 牛肉 thịt bò|Hình miếng thịt có vân; Hán Việt "nhục"|我不吃肉。|Wǒ bù chī ròu.|Tôi không ăn thịt.
鸡肉|jīròu|thịt gà|鸡 = gà|鸡 (gà) + 肉 (thịt)|我要鸡肉饭。|Wǒ yào jīròu fàn.|Tôi muốn cơm gà.
鱼|yú|cá|Đồng âm với 余 (dư dả): Tết hay ăn cá|Nhìn thấy đầu cá, thân và đuôi|他喜欢吃鱼。|Tā xǐhuan chī yú.|Anh ấy thích ăn cá.
鸡蛋|jīdàn|trứng gà|蛋 = trứng|鸡 (gà) + 蛋 (trứng)|早饭我吃两个鸡蛋。|Zǎofàn wǒ chī liǎng ge jīdàn.|Bữa sáng tôi ăn hai quả trứng.
水果|shuǐguǒ|trái cây|Gọi chung các loại quả|水 (nước) + 果 (quả): quả mọng nước|我每天吃水果。|Wǒ měitiān chī shuǐguǒ.|Tôi ăn trái cây mỗi ngày.
苹果|píngguǒ|táo|Quả táo|Hán Việt "bình quả"|这个苹果很甜。|Zhège píngguǒ hěn tián.|Quả táo này rất ngọt.
水|shuǐ|nước|喝水 = uống nước|Hình dòng nước đang chảy|请给我一杯水。|Qǐng gěi wǒ yì bēi shuǐ.|Cho tôi một cốc nước.
茶|chá|trà|Trà Trung Quốc thường uống không đường|艹 (cây) trên, 木 (gỗ) dưới: cây trà|我喜欢喝绿茶。|Wǒ xǐhuan hē lǜchá.|Tôi thích uống trà xanh.
咖啡|kāfēi|cà phê|Âm phiên từ "coffee"|Đọc "ca-phê" là gần đúng|我想要一杯咖啡。|Wǒ xiǎng yào yì bēi kāfēi.|Tôi muốn một ly cà phê.
牛奶|niúnǎi|sữa bò|牛 = bò, 奶 = sữa|牛 (bò) + 奶 (sữa)|孩子每天喝牛奶。|Háizi měitiān hē niúnǎi.|Trẻ con uống sữa mỗi ngày.
啤酒|píjiǔ|bia|酒 = rượu|Hán Việt "tỳ tửu"|我不喝啤酒。|Wǒ bù hē píjiǔ.|Tôi không uống bia.
汤|tāng|canh, súp|Món nước ăn kèm cơm|Bộ 氵 (nước) bên trái: món có nhiều nước|这个汤很好喝。|Zhège tāng hěn hǎohē.|Món canh này rất ngon.
包子|bāozi|bánh bao|zi đọc nhẹ|包 (gói) + 子: thứ được gói lại|早上我吃两个包子。|Zǎoshang wǒ chī liǎng ge bāozi.|Buổi sáng tôi ăn hai cái bánh bao.
饺子|jiǎozi|sủi cảo|Món truyền thống dịp Tết|Cả nhà quây quần gói sủi cảo, nhớ chữ 交 (giao)|我们一起包饺子。|Wǒmen yìqǐ bāo jiǎozi.|Chúng tôi cùng gói sủi cảo.
""",
        "dialog": ("Rủ nhau đi ăn", """
小明|你饿吗？|Nǐ è ma?|Bạn đói không?
小红|我很饿。我们去吃饭吧。|Wǒ hěn è. Wǒmen qù chīfàn ba.|Tôi rất đói. Chúng ta đi ăn thôi.
小明|你想吃什么？|Nǐ xiǎng chī shénme?|Bạn muốn ăn gì?
小红|我想吃面条。你呢？|Wǒ xiǎng chī miàntiáo. Nǐ ne?|Tôi muốn ăn mì. Còn bạn?
小明|我想吃米饭和鱼。|Wǒ xiǎng chī mǐfàn hé yú.|Tôi muốn ăn cơm và cá.
小红|好，我们也喝点儿茶吧。|Hǎo, wǒmen yě hē diǎnr chá ba.|Được, chúng ta cũng uống chút trà nhé.
"""),
    },
    {
        "id": "307", "title": "点菜与付款", "sub": "Ăn uống: gọi món & thanh toán (2)", "group": "Ăn uống", "week": 2,
        "words": """
餐厅|cāntīng|nhà hàng|餐 = bữa ăn, 厅 = sảnh|餐 (bữa) + 厅 (sảnh): "sảnh ăn uống"|这家餐厅很有名。|Zhè jiā cāntīng hěn yǒumíng.|Nhà hàng này rất nổi tiếng.
菜单|càidān|thực đơn|单 = tờ, danh sách|菜 (món) + 单 (tờ): tờ ghi các món|请给我菜单。|Qǐng gěi wǒ càidān.|Cho tôi xem thực đơn.
点菜|diǎn cài|gọi món|点 = chấm, chọn|点 = chấm tay vào món mình chọn|我们可以点菜了吗？|Wǒmen kěyǐ diǎn cài le ma?|Chúng tôi gọi món được chưa ạ?
服务员|fúwùyuán|nhân viên phục vụ|Gọi phục vụ cứ nói: 服务员！|Hán Việt "phục vụ viên"|服务员，这儿有人吗？|Fúwùyuán, zhèr yǒu rén ma?|Phục vụ ơi, ở đây có người ngồi không?
要|yào|muốn, cần, lấy|Gọi món: 我要 + món|Hán Việt "yếu": cần, muốn|我要一份炒饭。|Wǒ yào yí fèn chǎofàn.|Tôi lấy một phần cơm rang.
想|xiǎng|muốn, nghĩ|Nhẹ hơn 要; 想 + động từ|Có bộ 心 (tim) ở dưới: nghĩ bằng lòng|我想喝热茶。|Wǒ xiǎng hē rè chá.|Tôi muốn uống trà nóng.
来|lái|đến; cho (một món)|Gọi món kiểu quán: 来一碗汤 = cho một bát canh|Hán Việt "lai": đến|来一碗汤。|Lái yì wǎn tāng.|Cho một bát canh.
一份|yí fèn|một phần|Lượng từ cho suất ăn; 一 đổi thành yí trước thanh 4|份 = phần|这个菜一份多少钱？|Zhège cài yí fèn duōshao qián?|Món này một phần bao nhiêu tiền?
一杯|yì bēi|một cốc, một ly|Lượng từ cho đồ uống; 一 đọc yì trước thanh 1|杯 = 木 + 不: cốc làm bằng gỗ thời xưa|我要一杯可乐。|Wǒ yào yì bēi kělè.|Tôi lấy một ly cô-ca.
好吃|hǎochī|ngon (món ăn)|Dùng cho đồ ăn|好 (tốt) + 吃 (ăn)|这个菜真好吃！|Zhège cài zhēn hǎochī!|Món này ngon thật!
好喝|hǎohē|ngon (đồ uống)|Dùng cho đồ uống|好 (tốt) + 喝 (uống)|这杯茶很好喝。|Zhè bēi chá hěn hǎohē.|Ly trà này rất ngon.
辣|là|cay|不要太辣 = đừng cay quá|Bộ 辛 (cay đắng) bên trái|我不能吃辣。|Wǒ bù néng chī là.|Tôi không ăn cay được.
甜|tián|ngọt|Trái nghĩa với 苦 (đắng)|舌 (lưỡi) + 甘 (ngọt): lưỡi nếm vị ngọt|这个蛋糕太甜了。|Zhège dàngāo tài tián le.|Cái bánh này ngọt quá.
咸|xián|mặn|Hán Việt "hàm"|Nước biển mặn: nghĩ tới "hàm"|汤有点儿咸。|Tāng yǒudiǎnr xián.|Canh hơi mặn.
饿|è|đói|我饿了 = tôi đói rồi|饣 (ăn) + 我 (tôi): "tôi cần ăn"|我饿了，我们吃饭吧。|Wǒ è le, wǒmen chīfàn ba.|Tôi đói rồi, ăn cơm thôi.
渴|kě|khát|我渴了 = tôi khát rồi|氵 (nước) bên trái: cần nước|我渴了，想喝水。|Wǒ kě le, xiǎng hē shuǐ.|Tôi khát rồi, muốn uống nước.
买单|mǎidān|tính tiền|Gọi phục vụ thanh toán|买 (mua) + 单 (hóa đơn)|服务员，请买单。|Fúwùyuán, qǐng mǎidān.|Phục vụ ơi, xin tính tiền.
贵|guì|đắt|Trái nghĩa là 便宜 (piányi) = rẻ|Hán Việt "quý": đắt giá|这个有点儿贵。|Zhège yǒudiǎnr guì.|Cái này hơi đắt.
打包|dǎbāo|gói mang về|Hỏi: 可以打包吗？|打 (làm) + 包 (gói)|吃不完，请打包。|Chī bu wán, qǐng dǎbāo.|Ăn không hết, xin gói mang về.
不要|bú yào|không cần, đừng|不 đổi thành bú; 不要辣 = đừng cho cay|不 (không) + 要 (muốn)|我不要辣椒。|Wǒ bú yào làjiāo.|Tôi không lấy ớt.
""",
        "dialog": ("Gọi món trong nhà hàng", """
服务员|您好，这是菜单。|Nín hǎo, zhè shì càidān.|Chào quý khách, đây là thực đơn.
客人|谢谢。我要一份鸡肉饭，一杯茶。|Xièxie. Wǒ yào yí fèn jīròu fàn, yì bēi chá.|Cảm ơn. Tôi lấy một phần cơm gà và một ly trà.
服务员|要辣吗？|Yào là ma?|Quý khách có lấy cay không?
客人|不要太辣。|Bú yào tài là.|Đừng cay quá nhé.
客人|服务员，买单！|Fúwùyuán, mǎidān!|Phục vụ ơi, tính tiền!
服务员|好的，请等一下。|Hǎo de, qǐng děng yíxià.|Vâng, xin chờ một chút.
"""),
    },
    # ------------------------------------------------------------------ CHỈ ĐƯỜNG
    {
        "id": "308", "title": "方位词", "sub": "Chỉ đường: phương hướng & vị trí (1)", "group": "Chỉ đường", "week": 3,
        "words": """
左边|zuǒbian|bên trái|边 đọc nhẹ; còn nói 左面|Chữ 左 có 工 (dụng cụ): tay trái hay làm việc phụ|银行在左边。|Yínháng zài zuǒbian.|Ngân hàng ở bên trái.
右边|yòubian|bên phải|Trái nghĩa với 左边|Chữ 右 có 口 (miệng): tay phải cầm đũa đưa vào miệng|学校在右边。|Xuéxiào zài yòubian.|Trường học ở bên phải.
前面|qiánmian|phía trước|Chỉ vị trí ở phía trước một vật|Hán Việt "tiền diện"|前面有一家超市。|Qiánmian yǒu yì jiā chāoshì.|Phía trước có một siêu thị.
后面|hòumian|phía sau|Trái nghĩa với 前面|Hán Việt "hậu diện"|我在你后面。|Wǒ zài nǐ hòumian.|Tôi ở phía sau bạn.
上面|shàngmian|phía trên|Dùng cho vật nằm trên|Hán Việt "thượng diện"|书在桌子上面。|Shū zài zhuōzi shàngmian.|Sách ở trên bàn.
下面|xiàmian|phía dưới|Trái nghĩa với 上面|Hán Việt "hạ diện"|猫在椅子下面。|Māo zài yǐzi xiàmian.|Con mèo ở dưới ghế.
旁边|pángbiān|bên cạnh|Nơi sát cạnh một vật|旁 giống "bàng" trong "bàng quan"|酒店在银行旁边。|Jiǔdiàn zài yínháng pángbiān.|Khách sạn ở cạnh ngân hàng.
对面|duìmiàn|đối diện|Nơi ở phía bên kia đường|Hán Việt "đối diện"|超市在医院对面。|Chāoshì zài yīyuàn duìmiàn.|Siêu thị đối diện bệnh viện.
中间|zhōngjiān|ở giữa|Nằm giữa hai vật|Hán Việt "trung gian"|他站在我们中间。|Tā zhàn zài wǒmen zhōngjiān.|Anh ấy đứng giữa chúng tôi.
这里|zhèlǐ|ở đây|Khẩu ngữ hay nói 这儿 zhèr|这 (này, gần) + 里 (trong)|我住在这里。|Wǒ zhù zài zhèlǐ.|Tôi sống ở đây.
那里|nàlǐ|ở kia, ở đó|Khẩu ngữ hay nói 那儿 nàr|那 (kia, xa) + 里 (trong)|洗手间在那里。|Xǐshǒujiān zài nàlǐ.|Nhà vệ sinh ở đằng kia.
附近|fùjìn|gần đây, lân cận|Hỏi: 附近有...吗？|Hán Việt "phụ cận"|附近有地铁站吗？|Fùjìn yǒu dìtiězhàn ma?|Gần đây có ga tàu điện ngầm không?
东|dōng|đông|Chỉ hướng la bàn|Mặt trời 日 mọc sau cây 木 ở phía đông|学校在东边。|Xuéxiào zài dōngbian.|Trường ở phía đông.
南|nán|nam|越南 = "Việt Nam", nghĩa là phía nam của nước Việt|Hán Việt "nam"|越南在中国的南边。|Yuènán zài Zhōngguó de nánbian.|Việt Nam ở phía nam Trung Quốc.
西|xī|tây|Chỉ hướng la bàn|Chim về tổ lúc hoàng hôn, mặt trời lặn ở phía tây|太阳从西边下山。|Tàiyáng cóng xībian xiàshān.|Mặt trời lặn ở phía tây.
北|běi|bắc|Chỉ hướng la bàn|Hai người quay lưng vào nhau: "bắc" = quay lưng về phía nam|北京在中国北边。|Běijīng zài Zhōngguó běibian.|Bắc Kinh ở phía bắc Trung Quốc.
远|yuǎn|xa|Trái nghĩa với 近 (gần)|Bộ 辶 (đi) + 元: đi một quãng dài|学校离这里很远。|Xuéxiào lí zhèlǐ hěn yuǎn.|Trường cách đây rất xa.
""",
        "dialog": ("Hỏi vị trí ngân hàng", """
游客|请问，银行在哪儿？|Qǐngwèn, yínháng zài nǎr?|Xin hỏi, ngân hàng ở đâu?
路人|银行在超市旁边。|Yínháng zài chāoshì pángbiān.|Ngân hàng ở cạnh siêu thị.
游客|超市在哪儿？|Chāoshì zài nǎr?|Siêu thị ở đâu?
路人|超市在前面，银行在超市右边。|Chāoshì zài qiánmian, yínháng zài chāoshì yòubian.|Siêu thị ở phía trước, ngân hàng ở bên phải siêu thị.
游客|远吗？|Yuǎn ma?|Có xa không?
路人|不远，很近。|Bù yuǎn, hěn jìn.|Không xa, rất gần.
游客|谢谢！|Xièxie!|Cảm ơn!
路人|不客气。|Bú kèqi.|Không có gì.
"""),
    },
    {
        "id": "309", "title": "问路与交通", "sub": "Chỉ đường: hỏi đường & giao thông (2)", "group": "Chỉ đường", "week": 3,
        "words": """
去|qù|đi (đến)|去 + nơi chốn|Hán Việt "khứ": đi|我想去机场。|Wǒ xiǎng qù jīchǎng.|Tôi muốn đi sân bay.
到|dào|đến, tới|到 + nơi chốn = đến nơi|Hán Việt "đáo": tới|你几点到？|Nǐ jǐ diǎn dào?|Mấy giờ bạn đến?
走|zǒu|đi bộ, đi|走路 = đi bộ|Hình người đang sải chân bước|从这里走五分钟。|Cóng zhèlǐ zǒu wǔ fēnzhōng.|Đi bộ từ đây năm phút.
路|lù|đường|Con đường, lộ trình|足 (chân) + 各: nơi mỗi người đặt chân đi|这条路很长。|Zhè tiáo lù hěn cháng.|Con đường này rất dài.
路口|lùkǒu|ngã tư, chỗ giao đường|Chỗ cần rẽ hoặc dừng|路 (đường) + 口 (cửa, miệng)|到下一个路口左拐。|Dào xià yí ge lùkǒu zuǒ guǎi.|Đến ngã tư tiếp theo thì rẽ trái.
红绿灯|hónglǜdēng|đèn giao thông|Mốc quen thuộc khi chỉ đường|红 (đỏ) + 绿 (xanh) + 灯 (đèn)|过了红绿灯就到。|Guòle hónglǜdēng jiù dào.|Qua đèn giao thông là đến.
一直|yìzhí|thẳng, mãi|一直走 = đi thẳng|一 (một) + 直 (thẳng): một mạch thẳng|一直走，不要拐弯。|Yìzhí zǒu, bú yào guǎiwān.|Cứ đi thẳng, đừng rẽ.
往|wǎng|hướng về|往 + hướng + động từ|Hán Việt "vãng": đi về phía|往前走，再往右拐。|Wǎng qián zǒu, zài wǎng yòu guǎi.|Đi về phía trước, rồi rẽ phải.
拐|guǎi|rẽ|左拐 rẽ trái, 右拐 rẽ phải|Bộ 扌 (tay) + 另: bẻ tay lái sang hướng khác|在前面左拐。|Zài qiánmian zuǒ guǎi.|Rẽ trái ở phía trước.
公共汽车|gōnggòng qìchē|xe buýt|Nói tắt 公交车 gōngjiāochē|公共 (công cộng) + 汽车 (ô tô)|坐公共汽车去学校。|Zuò gōnggòng qìchē qù xuéxiào.|Đi xe buýt đến trường.
地铁|dìtiě|tàu điện ngầm|Phương tiện phổ biến ở thành phố lớn|地 (đất) + 铁 (sắt): đường sắt dưới đất|地铁很方便。|Dìtiě hěn fāngbiàn.|Tàu điện ngầm rất tiện.
出租车|chūzūchē|taxi|Còn gọi là 的士 dīshì|出租 (cho thuê) + 车 (xe)|我们打出租车去吧。|Wǒmen dǎ chūzūchē qù ba.|Chúng ta đi taxi nhé.
车站|chēzhàn|trạm xe, ga|Trạm xe buýt hoặc ga xe|车 (xe) + 站 (đứng, trạm)|车站在哪儿？|Chēzhàn zài nǎr?|Trạm xe ở đâu?
机场|jīchǎng|sân bay|Nơi máy bay cất, hạ cánh|机 (máy bay) + 场 (bãi)|机场离这儿很远。|Jīchǎng lí zhèr hěn yuǎn.|Sân bay cách đây rất xa.
酒店|jiǔdiàn|khách sạn|Còn gọi là 宾馆 bīnguǎn|酒 (rượu) + 店 (tiệm): xưa là quán rượu có chỗ nghỉ|我住在这家酒店。|Wǒ zhù zài zhè jiā jiǔdiàn.|Tôi ở khách sạn này.
洗手间|xǐshǒujiān|nhà vệ sinh|Lịch sự hơn 厕所|洗 (rửa) + 手 (tay) + 间 (phòng)|洗手间在二楼。|Xǐshǒujiān zài èr lóu.|Nhà vệ sinh ở tầng hai.
近|jìn|gần|Trái nghĩa với 远 (xa)|Bộ 辶 (đi) + 斤: chỉ đi một đoạn ngắn|地铁站离这儿很近。|Dìtiězhàn lí zhèr hěn jìn.|Ga tàu điện cách đây rất gần.
""",
        "dialog": ("Hỏi đường đến sân bay", """
游客|请问，去机场怎么走？|Qǐngwèn, qù jīchǎng zěnme zǒu?|Xin hỏi, đi sân bay đi thế nào?
路人|你可以坐地铁。|Nǐ kěyǐ zuò dìtiě.|Bạn có thể đi tàu điện ngầm.
游客|地铁站在哪儿？|Dìtiězhàn zài nǎr?|Ga tàu điện ngầm ở đâu?
路人|一直走，到红绿灯往左拐。|Yìzhí zǒu, dào hónglǜdēng wǎng zuǒ guǎi.|Đi thẳng, đến đèn giao thông thì rẽ trái.
游客|远不远？|Yuǎn bu yuǎn?|Có xa không?
路人|不远，走五分钟就到。|Bù yuǎn, zǒu wǔ fēnzhōng jiù dào.|Không xa, đi bộ năm phút là đến.
游客|谢谢你！|Xièxie nǐ!|Cảm ơn bạn!
路人|不客气。|Bú kèqi.|Không có gì.
"""),
    },
    # ------------------------------------------------------------------ CÂU HỎI
    {
        "id": "310", "title": "疑问词", "sub": "Câu hỏi: từ để hỏi (1)", "group": "Câu hỏi", "week": 4,
        "words": """
吗|ma|không? (trợ từ nghi vấn)|Thêm vào cuối câu trần thuật để thành câu hỏi có/không|Giống "à/ư" cuối câu tiếng Việt|你是学生吗？|Nǐ shì xuésheng ma?|Bạn là học sinh à?
呢|ne|còn... thì sao?|Hỏi lại, không cần nói lại cả câu: 你呢？|Giống "thế còn...?" trong tiếng Việt|我很好，你呢？|Wǒ hěn hǎo, nǐ ne?|Tôi khỏe, còn bạn?
什么|shénme|cái gì|Đặt đúng chỗ của phần cần hỏi, không đảo trật tự câu|Thay vào chỗ danh từ: 这是什么？|这是什么？|Zhè shì shénme?|Đây là cái gì?
谁|shéi|ai|Cũng đọc shuí|讠 (lời nói) + 隹: hỏi xem "ai" đang nói|他是谁？|Tā shì shéi?|Anh ấy là ai?
哪|nǎ|nào|Luôn đi với lượng từ hoặc danh từ: 哪国人|Có 口 (miệng) để hỏi "cái nào"|你喜欢哪个？|Nǐ xǐhuan nǎ ge?|Bạn thích cái nào?
哪儿|nǎr|ở đâu|Miền Nam hay nói 哪里 nǎlǐ|哪 (nào) + 儿: "chỗ nào"|你住在哪儿？|Nǐ zhù zài nǎr?|Bạn sống ở đâu?
几|jǐ|mấy (số lượng nhỏ)|Hỏi số dưới khoảng 10: giờ, ngày, số người|Hình cái ghế đẩu nhỏ: số nhỏ thôi|你有几个朋友？|Nǐ yǒu jǐ ge péngyou?|Bạn có mấy người bạn?
多少|duōshao|bao nhiêu|Hỏi số lớn hoặc giá tiền|多 (nhiều) + 少 (ít): "nhiều hay ít?"|这个多少钱？|Zhège duōshao qián?|Cái này bao nhiêu tiền?
怎么|zěnme|thế nào, làm sao|怎么 + động từ: hỏi cách làm|Hán Việt "chẩm ma"|这个字怎么读？|Zhège zì zěnme dú?|Chữ này đọc thế nào?
怎么样|zěnmeyàng|như thế nào|Hỏi ý kiến hoặc tình hình|怎么 + 样 (kiểu): "kiểu gì?"|今天天气怎么样？|Jīntiān tiānqì zěnmeyàng?|Hôm nay thời tiết thế nào?
为什么|wèi shénme|tại sao|Đứng đầu câu; trả lời bằng 因为 (bởi vì)|为 (vì) + 什么 (cái gì): "vì cái gì?"|你为什么学中文？|Nǐ wèishénme xué Zhōngwén?|Tại sao bạn học tiếng Trung?
什么时候|shénme shíhou|khi nào|Hỏi thời điểm|什么 (gì) + 时候 (lúc)|你什么时候来？|Nǐ shénme shíhou lái?|Khi nào bạn đến?
多大|duō dà|bao nhiêu tuổi|Hỏi tuổi người cùng trang lứa hoặc trẻ hơn|多 (bao nhiêu) + 大 (lớn)|你今年多大？|Nǐ jīnnián duō dà?|Năm nay bạn bao nhiêu tuổi?
能|néng|có thể (năng lực, điều kiện)|Hỏi khả năng hoặc điều kiện cho phép: 能...吗？|Hán Việt "năng"|你能帮我吗？|Nǐ néng bāng wǒ ma?|Bạn giúp tôi được không?
可以|kěyǐ|được, có thể|Xin phép: 可以...吗？|Hán Việt "khả dĩ"|我可以坐这儿吗？|Wǒ kěyǐ zuò zhèr ma?|Tôi ngồi đây được không?
有没有|yǒu méiyǒu|có... không|Dạng câu hỏi chính phản, thay cho 吗|有 (có) + 没有 (không có)|你有没有时间？|Nǐ yǒu méiyǒu shíjiān?|Bạn có thời gian không?
""",
        "dialog": ("Hỏi thăm làm quen", """
小美|你叫什么名字？|Nǐ jiào shénme míngzi?|Bạn tên là gì?
大卫|我叫大卫。你呢？|Wǒ jiào Dàwèi. Nǐ ne?|Tôi tên David. Còn bạn?
小美|我叫小美。你是哪国人？|Wǒ jiào Xiǎo Měi. Nǐ shì nǎ guó rén?|Tôi tên Tiểu Mỹ. Bạn là người nước nào?
大卫|我是美国人。你今年多大？|Wǒ shì Měiguó rén. Nǐ jīnnián duō dà?|Tôi là người Mỹ. Năm nay bạn bao nhiêu tuổi?
小美|我二十岁。你住在哪儿？|Wǒ èrshí suì. Nǐ zhù zài nǎr?|Tôi hai mươi tuổi. Bạn sống ở đâu?
大卫|我住在河内。|Wǒ zhù zài Hénèi.|Tôi sống ở Hà Nội.
"""),
    },
    {
        "id": "311", "title": "回答与沟通", "sub": "Câu hỏi: trả lời & giao tiếp (2)", "group": "Câu hỏi", "week": 4,
        "words": """
知道|zhīdào|biết|Biết một thông tin hay một sự việc|Hán Việt "tri đạo"|我知道。|Wǒ zhīdào.|Tôi biết.
不知道|bù zhīdào|không biết|Trả lời khi không rõ; 不 vẫn đọc bù vì sau là thanh 1|不 + 知道|对不起，我不知道。|Duìbuqǐ, wǒ bù zhīdào.|Xin lỗi, tôi không biết.
懂|dǒng|hiểu|听懂 = nghe hiểu, 看懂 = đọc hiểu|Bộ 忄 (tâm) bên trái: hiểu bằng lòng|你懂了吗？|Nǐ dǒng le ma?|Bạn hiểu chưa?
听不懂|tīng bu dǒng|nghe không hiểu|Cứu cánh số một của người mới học|听 (nghe) + 不 + 懂 (hiểu)|我听不懂，请慢一点儿。|Wǒ tīng bu dǒng, qǐng màn yìdiǎnr.|Tôi nghe không hiểu, xin nói chậm một chút.
会|huì|biết (làm), sẽ|Chỉ kỹ năng học mà có|Hán Việt "hội"|我会说一点儿中文。|Wǒ huì shuō yìdiǎnr Zhōngwén.|Tôi biết nói một chút tiếng Trung.
说|shuō|nói|Bộ 讠 (lời nói) bên trái|讠 (lời nói) + 兑: lời thốt ra|请你再说一遍。|Qǐng nǐ zài shuō yí biàn.|Xin bạn nói lại một lần.
问|wèn|hỏi|问 + người + câu hỏi|门 (cửa) + 口 (miệng): đứng trước cửa mà hỏi|我可以问你一个问题吗？|Wǒ kěyǐ wèn nǐ yí ge wèntí ma?|Tôi hỏi bạn một câu được không?
慢|màn|chậm|慢一点儿 = chậm một chút|Bộ 忄 (tâm) + 曼: lòng thong thả|请说慢一点儿。|Qǐng shuō màn yìdiǎnr.|Xin nói chậm một chút.
再|zài|lại, nữa|Dùng cho việc chưa xảy ra: 再说一遍|Hán Việt "tái": lại|请再说一次。|Qǐng zài shuō yí cì.|Xin nói lại một lần nữa.
一遍|yí biàn|một lượt, một lần|Nhấn vào cả quá trình từ đầu đến cuối|一 (một) + 遍 (khắp)|请再读一遍。|Qǐng zài dú yí biàn.|Xin đọc lại một lượt.
帮忙|bāngmáng|giúp đỡ|Có thể tách: 帮我一个忙|帮 (giúp) + 忙 (bận): giúp lúc người ta bận|你能帮忙吗？|Nǐ néng bāngmáng ma?|Bạn giúp một tay được không?
意思|yìsi|ý nghĩa|Hỏi: 这是什么意思？|意 (ý) + 思 (nghĩ)|这个词是什么意思？|Zhège cí shì shénme yìsi?|Từ này nghĩa là gì?
对|duì|đúng|Xác nhận lời người khác nói|Hán Việt "đối": 对 = đúng với sự thật|对，你说得对。|Duì, nǐ shuō de duì.|Đúng, bạn nói đúng.
不对|bú duì|không đúng, sai|不 đổi thành bú trước thanh 4|不 + 对|不对，是这个。|Bú duì, shì zhège.|Không đúng, là cái này.
行|xíng|được, ổn|Đồng ý: 行！/ Từ chối: 不行|Hán Việt "hành": việc "hành" được thì là ổn|明天去，行吗？|Míngtiān qù, xíng ma?|Mai đi, được không?
不好意思|bù hǎoyìsi|ngại quá, xin lỗi|Dùng khi làm phiền, nhẹ hơn 对不起|不 + 好意思: không còn mặt mũi nào|不好意思，请让一下。|Bù hǎoyìsi, qǐng ràng yíxià.|Xin lỗi, cho tôi qua một chút.
""",
        "dialog": ("Nghe không hiểu trên lớp", """
学生|老师，对不起，我听不懂。|Lǎoshī, duìbuqǐ, wǒ tīng bu dǒng.|Thưa cô, xin lỗi, em nghe không hiểu.
老师|没关系。我再说一遍。|Méi guānxi. Wǒ zài shuō yí biàn.|Không sao. Cô nói lại một lần nữa.
学生|请说慢一点儿。|Qǐng shuō màn yìdiǎnr.|Xin cô nói chậm một chút ạ.
老师|好的。你懂了吗？|Hǎo de. Nǐ dǒng le ma?|Được. Em hiểu chưa?
学生|懂了，谢谢老师！|Dǒng le, xièxie lǎoshī!|Em hiểu rồi, cảm ơn cô!
"""),
    },
    # ------------------------------------------------------------------ THỜI GIAN
    {
        "id": "312", "title": "时间（一）", "sub": "Thời gian: ngày giờ (1)", "group": "Thời gian", "week": 5,
        "words": """
今天|jīntiān|hôm nay|今 = nay, 天 = ngày|Hán Việt "kim thiên"|今天天气很好。|Jīntiān tiānqì hěn hǎo.|Hôm nay thời tiết rất đẹp.
明天|míngtiān|ngày mai|Từ chỉ thời gian đứng trước động từ|Hán Việt "minh thiên"|明天我有课。|Míngtiān wǒ yǒu kè.|Ngày mai tôi có tiết học.
昨天|zuótiān|hôm qua|Dùng cho việc đã xảy ra|Hán Việt "tạc thiên"|昨天我很忙。|Zuótiān wǒ hěn máng.|Hôm qua tôi rất bận.
现在|xiànzài|bây giờ|Đứng đầu câu hoặc sau chủ ngữ|Hán Việt "hiện tại"|现在我在家。|Xiànzài wǒ zài jiā.|Bây giờ tôi ở nhà.
早上|zǎoshang|buổi sáng|Từ sáng sớm đến khoảng 9-10 giờ|早 (sớm) + 上: lúc mặt trời mới lên|我早上七点起床。|Wǒ zǎoshang qī diǎn qǐchuáng.|Tôi dậy lúc bảy giờ sáng.
中午|zhōngwǔ|buổi trưa|Khoảng 11 giờ đến 1 giờ chiều|Hán Việt "trung ngọ"|中午我吃米饭。|Zhōngwǔ wǒ chī mǐfàn.|Buổi trưa tôi ăn cơm.
下午|xiàwǔ|buổi chiều|Sau buổi trưa đến chiều tối|Hán Việt "hạ ngọ"|下午三点见。|Xiàwǔ sān diǎn jiàn.|Ba giờ chiều gặp nhé.
晚上|wǎnshang|buổi tối|Từ chiều tối đến đêm|Hán Việt "vãn thượng"|晚上我看电视。|Wǎnshang wǒ kàn diànshì.|Buổi tối tôi xem ti vi.
点|diǎn|giờ (mốc giờ đúng)|三点 = 3 giờ; chỉ mốc thời gian|Mỗi chấm trên mặt đồng hồ là một giờ|现在三点。|Xiànzài sān diǎn.|Bây giờ là 3 giờ.
分|fēn|phút|八点十分 = 8 giờ 10 phút|Hán Việt "phân"|现在是八点十分。|Xiànzài shì bā diǎn shí fēn.|Bây giờ là 8 giờ 10 phút.
半|bàn|rưỡi, một nửa|三点半 = 3 giờ rưỡi|Hán Việt "bán": một nửa|我们七点半吃饭。|Wǒmen qī diǎn bàn chīfàn.|Chúng tôi ăn cơm lúc 7 giờ rưỡi.
小时|xiǎoshí|giờ đồng hồ (khoảng thời gian)|Phân biệt: 点 là mốc giờ, 小时 là độ dài|小 + 时: "tiểu thời"|我学两个小时中文。|Wǒ xué liǎng ge xiǎoshí Zhōngwén.|Tôi học tiếng Trung hai tiếng.
年|nián|năm|Đi sau số: 一年, 两年|Hán Việt "niên"|我学了一年中文。|Wǒ xuéle yì nián Zhōngwén.|Tôi học tiếng Trung được một năm.
月|yuè|tháng|一月 = tháng một, 二月 = tháng hai|Hình mặt trăng khuyết|十二月很冷。|Shí'èr yuè hěn lěng.|Tháng mười hai rất lạnh.
号|hào|ngày (trong tháng)|Khẩu ngữ: 五号 = ngày 5; văn viết dùng 日|Hán Việt "hiệu"|今天是二十四号。|Jīntiān shì èrshísì hào.|Hôm nay là ngày 24.
星期|xīngqī|tuần, thứ|星期一...星期六; Chủ nhật là 星期天 hoặc 星期日|Hán Việt "tinh kỳ"|今天星期四。|Jīntiān xīngqīsì.|Hôm nay là thứ Năm.
""",
        "dialog": ("Hỏi giờ và lịch", """
小明|现在几点？|Xiànzài jǐ diǎn?|Bây giờ mấy giờ?
小红|现在三点半。|Xiànzài sān diǎn bàn.|Bây giờ là ba giờ rưỡi.
小明|今天星期几？|Jīntiān xīngqī jǐ?|Hôm nay thứ mấy?
小红|今天星期五。|Jīntiān xīngqīwǔ.|Hôm nay thứ Sáu.
小明|明天你有时间吗？|Míngtiān nǐ yǒu shíjiān ma?|Ngày mai bạn có thời gian không?
小红|明天早上我有课，下午有时间。|Míngtiān zǎoshang wǒ yǒu kè, xiàwǔ yǒu shíjiān.|Sáng mai tôi có tiết học, buổi chiều có thời gian.
"""),
    },
    {
        "id": "313", "title": "时间（二）", "sub": "Thời gian: tần suất & thứ tự (2)", "group": "Thời gian", "week": 5,
        "words": """
周末|zhōumò|cuối tuần|Thứ Bảy và Chủ nhật|周 (tuần) + 末 (cuối)|周末你有空吗？|Zhōumò nǐ yǒu kòng ma?|Cuối tuần bạn rảnh không?
每天|měitiān|mỗi ngày|每 + lượng từ/danh từ: 每年, 每月|每 (mỗi) + 天 (ngày)|我每天学习中文。|Wǒ měitiān xuéxí Zhōngwén.|Mỗi ngày tôi học tiếng Trung.
今年|jīnnián|năm nay|Cùng khuôn với 今天|今 (nay) + 年 (năm)|今年我二十五岁。|Jīnnián wǒ èrshíwǔ suì.|Năm nay tôi 25 tuổi.
明年|míngnián|sang năm|明 chỉ "kế tiếp"|明 (sáng, tiếp theo) + 年|明年我想去北京。|Míngnián wǒ xiǎng qù Běijīng.|Sang năm tôi muốn đi Bắc Kinh.
去年|qùnián|năm ngoái|去 ở đây nghĩa là "đã qua"|去 (đã đi qua) + 年|去年我去了上海。|Qùnián wǒ qùle Shànghǎi.|Năm ngoái tôi đã đến Thượng Hải.
以前|yǐqián|trước đây|Nói về quá khứ|Hán Việt "dĩ tiền"|以前我不会说中文。|Yǐqián wǒ bú huì shuō Zhōngwén.|Trước đây tôi không biết nói tiếng Trung.
以后|yǐhòu|sau này|Nói về tương lai|Hán Việt "dĩ hậu"|以后我们常常见面。|Yǐhòu wǒmen chángcháng jiànmiàn.|Sau này chúng ta thường gặp nhau.
已经|yǐjīng|đã, rồi|Thường đi với 了 cuối câu|Hán Việt "dĩ kinh"|我已经吃饭了。|Wǒ yǐjīng chīfàn le.|Tôi ăn cơm rồi.
马上|mǎshàng|ngay lập tức|马上 + động từ|马 (ngựa) + 上 (lên): lên ngựa là phóng đi ngay|我马上到。|Wǒ mǎshàng dào.|Tôi đến ngay.
先|xiān|trước|先...然后...: trước... sau đó...|Hán Việt "tiên": trước|你先吃，我等一下。|Nǐ xiān chī, wǒ děng yíxià.|Bạn ăn trước, tôi đợi một lát.
然后|ránhòu|sau đó|Nối hai hành động nối tiếp|Hán Việt "nhiên hậu"|先吃饭，然后去玩。|Xiān chīfàn, ránhòu qù wán.|Ăn cơm trước, sau đó đi chơi.
常常|chángcháng|thường xuyên|Đứng trước động từ|常 lặp lại hai lần: xảy ra lặp đi lặp lại|我常常喝咖啡。|Wǒ chángcháng hē kāfēi.|Tôi thường uống cà phê.
有时候|yǒu shíhou|thỉnh thoảng|有 + 时候: "có lúc"|有 (có) + 时候 (lúc)|我有时候坐地铁。|Wǒ yǒu shíhou zuò dìtiě.|Thỉnh thoảng tôi đi tàu điện ngầm.
时间|shíjiān|thời gian|没有时间 = không có thời gian|Hán Việt "thời gian"|我没有时间。|Wǒ méiyǒu shíjiān.|Tôi không có thời gian.
等|děng|đợi, chờ|请等一下 = xin chờ một chút|竹 (tre) + 寺 (chùa): ngồi đợi dưới bóng tre ở chùa|请等一下。|Qǐng děng yíxià.|Xin chờ một chút.
快|kuài|nhanh|Trái nghĩa với 慢 (chậm)|Bộ 忄 (tâm) + 夬: lòng nóng thì làm nhanh|你走得太快了。|Nǐ zǒu de tài kuài le.|Bạn đi nhanh quá.
""",
        "dialog": ("Hẹn cuối tuần", """
小明|周末你有时间吗？|Zhōumò nǐ yǒu shíjiān ma?|Cuối tuần bạn có thời gian không?
小红|有。我们一起吃饭吧。|Yǒu. Wǒmen yìqǐ chīfàn ba.|Có. Chúng ta cùng đi ăn nhé.
小明|好，什么时候？|Hǎo, shénme shíhou?|Được, khi nào?
小红|星期六晚上，行吗？|Xīngqīliù wǎnshang, xíng ma?|Tối thứ Bảy, được không?
小明|行，星期六见！|Xíng, xīngqīliù jiàn!|Được, thứ Bảy gặp nhé!
"""),
    },
    # ------------------------------------------------------------------ CẢM XÚC
    {
        "id": "314", "title": "情绪（一）", "sub": "Cảm xúc: trạng thái & tình cảm (1)", "group": "Cảm xúc", "week": 5,
        "words": """
开心|kāixīn|vui vẻ|Khẩu ngữ, thân mật|开 (mở) + 心 (lòng): lòng mở ra|今天我很开心。|Jīntiān wǒ hěn kāixīn.|Hôm nay tôi rất vui.
快乐|kuàilè|hạnh phúc, vui|生日快乐 = chúc mừng sinh nhật|Hán Việt "khoái lạc"|祝你生日快乐！|Zhù nǐ shēngrì kuàilè!|Chúc bạn sinh nhật vui vẻ!
难过|nánguò|buồn|Chỉ nỗi buồn trong lòng|难 (khó) + 过 (trải qua): khó mà vượt qua|他今天很难过。|Tā jīntiān hěn nánguò.|Hôm nay anh ấy rất buồn.
生气|shēngqì|tức giận|别生气 = đừng giận|生 (sinh ra) + 气 (hơi): nổi hơi giận|别生气，我错了。|Bié shēngqì, wǒ cuò le.|Đừng giận, tôi sai rồi.
害怕|hàipà|sợ|Sợ hãi|害 (hại) + 怕 (sợ)|我害怕黑暗。|Wǒ hàipà hēi'àn.|Tôi sợ bóng tối.
紧张|jǐnzhāng|căng thẳng, hồi hộp|Trước kỳ thi, phỏng vấn|紧 (chặt) + 张 (căng): dây đàn căng|考试前我很紧张。|Kǎoshì qián wǒ hěn jǐnzhāng.|Trước kỳ thi tôi rất hồi hộp.
累|lèi|mệt|Mệt thể chất lẫn tinh thần|Nhớ 田 (ruộng) + 糸 (sợi): làm ruộng dệt vải thì mệt|我今天很累。|Wǒ jīntiān hěn lèi.|Hôm nay tôi rất mệt.
忙|máng|bận|最近很忙 = dạo này rất bận|忄 (tâm) + 亡 (mất): bận đến "mất" cả tâm trí|最近你忙吗？|Zuìjìn nǐ máng ma?|Dạo này bạn bận không?
喜欢|xǐhuan|thích|喜欢 + danh từ hoặc động từ|Hán Việt "hỉ hoan"|我喜欢听音乐。|Wǒ xǐhuan tīng yīnyuè.|Tôi thích nghe nhạc.
爱|ài|yêu|Mạnh hơn 喜欢; hay dùng với gia đình|Chữ 爱 có 心 (tim) ở giữa: yêu từ trái tim|我爱我的家人。|Wǒ ài wǒ de jiārén.|Tôi yêu gia đình tôi.
讨厌|tǎoyàn|ghét, đáng ghét|Trái nghĩa với 喜欢|Hán Việt "thảo yếm"|我讨厌下雨天。|Wǒ tǎoyàn xiàyǔ tiān.|Tôi ghét ngày mưa.
担心|dānxīn|lo lắng|别担心 = đừng lo|担 (gánh) + 心 (lòng): gánh nặng trong lòng|别担心，没问题。|Bié dānxīn, méi wèntí.|Đừng lo, không vấn đề gì.
放松|fàngsōng|thư giãn|Nghỉ ngơi cho nhẹ đầu|放 (thả) + 松 (lỏng)|周末我想好好放松。|Zhōumò wǒ xiǎng hǎohǎo fàngsōng.|Cuối tuần tôi muốn thư giãn cho thật tốt.
舒服|shūfu|dễ chịu, khỏe|不舒服 = không khỏe, khó chịu|Hán Việt "thư phục"|这个沙发很舒服。|Zhège shāfā hěn shūfu.|Chiếc sofa này rất thoải mái.
""",
        "dialog": ("Trước ngày thi", """
小明|你今天怎么样？|Nǐ jīntiān zěnmeyàng?|Hôm nay bạn thế nào?
小红|我很累，也有点儿紧张。|Wǒ hěn lèi, yě yǒudiǎnr jǐnzhāng.|Tôi rất mệt, cũng hơi hồi hộp.
小明|为什么？|Wèi shénme?|Tại sao?
小红|明天有考试。|Míngtiān yǒu kǎoshì.|Ngày mai có kỳ thi.
小明|别担心，放松一下吧。|Bié dānxīn, fàngsōng yíxià ba.|Đừng lo, thư giãn một chút đi.
小红|谢谢你。|Xièxie nǐ.|Cảm ơn bạn.
"""),
    },
    {
        "id": "315", "title": "情绪（二）", "sub": "Cảm xúc: mức độ & cảm nhận (2)", "group": "Cảm xúc", "week": 5,
        "words": """
很|hěn|rất|Đứng trước tính từ; nhiều khi chỉ để nối câu, nghĩa nhẹ|Trong 他很高, 很 chỉ nối câu, đừng dịch "rất" quá mạnh|今天很热。|Jīntiān hěn rè.|Hôm nay rất nóng.
非常|fēicháng|vô cùng|Mạnh hơn 很|非 (không) + 常 (thường): "không bình thường"|这个菜非常好吃。|Zhège cài fēicháng hǎochī.|Món này vô cùng ngon.
太|tài|quá|Dùng cấu trúc 太...了|Hán Việt "thái": quá|太贵了！|Tài guì le!|Đắt quá!
有点儿|yǒudiǎnr|hơi (thường ý tiêu cực)|有点儿 + tính từ: 有点儿累|有 (có) + 点儿 (một chút)|我有点儿累。|Wǒ yǒudiǎnr lèi.|Tôi hơi mệt.
有意思|yǒu yìsi|thú vị|Trái nghĩa 没意思|有 (có) + 意思 (ý nghĩa)|这本书很有意思。|Zhè běn shū hěn yǒu yìsi.|Quyển sách này rất thú vị.
无聊|wúliáo|chán, tẻ nhạt|Nhàm chán|无 (không) + 聊 (chuyện): không có gì để nói, để làm|我觉得很无聊。|Wǒ juéde hěn wúliáo.|Tôi thấy rất chán.
满意|mǎnyì|hài lòng|对...很满意|满 (đầy) + 意 (ý): lòng đầy mãn nguyện|我对这里很满意。|Wǒ duì zhèlǐ hěn mǎnyì.|Tôi rất hài lòng về chỗ này.
失望|shīwàng|thất vọng|Trái nghĩa 满意|Hán Việt "thất vọng"|我对结果很失望。|Wǒ duì jiéguǒ hěn shīwàng.|Tôi rất thất vọng với kết quả.
感动|gǎndòng|cảm động|Bị lay động trong lòng, hay nói về câu chuyện, hành động đẹp|Hán Việt "cảm động"|这个故事让我很感动。|Zhège gùshi ràng wǒ hěn gǎndòng.|Câu chuyện này làm tôi rất cảm động.
吃惊|chījīng|ngạc nhiên|Bất ngờ, giật mình|吃 (chịu) + 惊 (giật mình)|听到这个消息，我很吃惊。|Tīngdào zhège xiāoxi, wǒ hěn chījīng.|Nghe tin này, tôi rất ngạc nhiên.
想念|xiǎngniàn|nhớ (ai đó)|Nhớ người xa|Hán Việt "tưởng niệm"|我很想念我的家人。|Wǒ hěn xiǎngniàn wǒ de jiārén.|Tôi rất nhớ gia đình mình.
希望|xīwàng|hy vọng|希望 + mệnh đề|Hán Việt "hy vọng"|我希望你快乐。|Wǒ xīwàng nǐ kuàilè.|Tôi hy vọng bạn hạnh phúc.
觉得|juéde|cảm thấy, thấy rằng|Nêu ý kiến: 我觉得...|觉 (cảm giác) + 得|我觉得中文很有意思。|Wǒ juéde Zhōngwén hěn yǒu yìsi.|Tôi thấy tiếng Trung rất thú vị.
感觉|gǎnjué|cảm giác|Cảm nhận bằng cơ thể hoặc giác quan|Hán Việt "cảm giác"|我感觉有点儿冷。|Wǒ gǎnjué yǒudiǎnr lěng.|Tôi cảm thấy hơi lạnh.
""",
        "dialog": ("Nhận xét về quán ăn", """
小美|这家餐厅怎么样？|Zhè jiā cāntīng zěnmeyàng?|Nhà hàng này thế nào?
大卫|我觉得非常好吃，我很满意。|Wǒ juéde fēicháng hǎochī, wǒ hěn mǎnyì.|Tôi thấy vô cùng ngon, tôi rất hài lòng.
小美|贵吗？|Guì ma?|Có đắt không?
大卫|有点儿贵，但是我很满意。|Yǒudiǎnr guì, dànshì wǒ hěn mǎnyì.|Hơi đắt, nhưng tôi rất hài lòng.
小美|我也觉得太好吃了！|Wǒ yě juéde tài hǎochī le!|Tôi cũng thấy ngon quá!
大卫|我希望我们再来。|Wǒ xīwàng wǒmen zài lái.|Tôi hy vọng chúng ta sẽ đến lại.
"""),
    },
]
