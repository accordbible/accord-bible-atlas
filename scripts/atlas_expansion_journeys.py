#!/usr/bin/env python3
"""
Expansion Module 4 (14 maps): Complete Canonical Journey Coverage
(Priority A: 10 Iconic Standalone Journeys + Priority B: 4 Regional/Local Journeys)
Brings 34_Bible_Atlas from 150 -> 164 maps (328 4K UHD PNGs).
"""


def get_expansion_journeys():
    return [
        # =====================================================================
        # PRIORITY A — 10 ICONIC STANDALONE JOURNEYS
        # =====================================================================

        # A1. Abraham's Three-Day Journey to Mount Moriah (Gen 22:1-19)
        {
            "id": "001_022_002", "volume": "Vol 1: Genesis & Patriarchs", "book": 1, "chapter": 22, "verse": 2,
            "bounds": {"lon_min": 34.35, "lon_max": 35.75, "lat_min": 31.05, "lat_max": 32.02},
            "title_en": "ABRAHAM’S THREE-DAY JOURNEY TO MOUNT MORIAH",
            "subtitle_en": "GENESIS 22:1–19 · BEERSHEBA ALONG THE PATRIARCHAL RIDGE TO MORIAH",
            "title_tc": "亞伯拉罕三日赴摩利亞山之路",
            "subtitle_tc": "創世記 22:1–19 · 從別是巴沿山地大道北上摩利亞山獻以撒",
            "sidebar_title_en": "THE JOURNEY OF TESTING", "sidebar_title_tc": "信心考驗行程",
            "water_labels": [{"lon": 35.48, "lat": 31.42, "en": "DEAD SEA", "tc": "死海"}],
            "region_labels": [
                {"lon": 34.72, "lat": 31.28, "en": "NEGEV", "tc": "南地"},
                {"lon": 35.12, "lat": 31.60, "en": "HILL COUNTRY OF JUDAH", "tc": "猶大山地"},
            ],
            "stops": [
                {"place": "beersheba", "en": "Beersheba (Day 1 Departure)", "tc": "別是巴（首日起行）", "note_en": "Abraham rises early, saddles his donkey, and sets out with Isaac", "note_tc": "亞伯拉罕清早備驢，攜以撒與僕人起行（22:3）"},
                {"place": "hebron", "en": "Hebron / Mamre (Day 2)", "tc": "希伯崙／幔利（第二日）", "note_en": "Travels north along the central mountain ridge past Hebron", "note_tc": "沿中央山地脊道北行途經希伯崙"},
                {"place": "bethlehem", "en": "Ephrath / Bethlehem (Day 3 Sighting)", "tc": "以法他／伯利恆（第三日遠望）", "note_en": "On the third day Abraham lifts his eyes and sees the place afar off", "note_tc": "第三日舉目遠遠望見神所指示之地（22:4）"},
                {"place": "moriah", "en": "Mount Moriah (Yahweh-Jireh)", "tc": "摩利亞山（耶和華以勒）", "note_en": "God provides a ram in Isaac’s place — future Temple Mount (2 Chr 3:1)", "note_tc": "神預備公羊代替以撒，後成為聖殿山（代下 3:1）"},
            ],
            "routes": [
                {"style": "primary", "points": ["beersheba", "hebron", "bethlehem", "moriah"]},
                {"style": "return", "points": ["moriah", "bethlehem", "hebron", "beersheba"]},
            ],
            "legend": [
                {"style": "primary", "en": "Three-Day Ascent North to Mount Moriah", "tc": "三日北上摩利亞山之路"},
                {"style": "return", "en": "Joyful Return to Beersheba (Gen 22:19)", "tc": "蒙神預備後返回別是巴（創 22:19）"},
            ],
        },

        # A2. David's Procession of the Ark to Jerusalem (2 Sam 6:1-19)
        {
            "id": "010_006_002", "volume": "Vol 3: Judges & Monarchy", "book": 10, "chapter": 6, "verse": 2,
            "bounds": {"lon_min": 34.82, "lon_max": 35.50, "lat_min": 31.65, "lat_max": 32.02},
            "title_en": "DAVID’S PROCESSION OF THE ARK TO JERUSALEM",
            "subtitle_en": "2 SAMUEL 6:1–19 · FROM KIRIATH-JEARIM TO THE CITY OF DAVID",
            "title_tc": "大衛迎接約櫃入耶路撒冷",
            "subtitle_tc": "撒母耳記下 6:1–19 · 從基列耶琳經俄別以東家歡慶迎入大衛城",
            "sidebar_title_en": "STAGES OF THE ARK’S ENTRY", "sidebar_title_tc": "迎回約櫃各站",
            "region_labels": [
                {"lon": 34.96, "lat": 31.74, "en": "SHEPHELAH BORDER", "tc": "示非拉邊界"},
                {"lon": 35.34, "lat": 31.84, "en": "BENJAMIN", "tc": "便雅憫地"},
            ],
            "stops": [
                {"place": "kiriath_jearim", "en": "Kiriath-jearim (Baale-judah)", "tc": "基列耶琳（巴拉猶大）", "note_en": "Ark rested 20+ years in Abinadab’s house before David gathers 30,000 men", "note_tc": "約櫃停放亞比拿達家多年，大衛率三萬精兵起運（6:2）"},
                {"place": "perez_uzzah", "en": "Threshing Floor of Nacon (Perez-uzzah)", "tc": "拿艮的禾場（毗列斯烏撒）", "note_en": "Oxen stumble; Uzzah touches the Ark and dies — procession halts in awe", "note_tc": "牛失前蹄，烏撒伸手扶約櫃被擊殺，隊伍暫停（6:6–8）"},
                {"place": "obed_edom", "en": "House of Obed-edom the Gittite", "tc": "迦特人俄別以東家", "note_en": "Ark stays 3 months; the LORD richly blesses Obed-edom’s household", "note_tc": "約櫃停留三個月，耶和華大大賜福俄別以東全家（6:11）"},
                {"place": "jerusalem", "en": "City of David (Jerusalem)", "tc": "大衛城（耶路撒冷）", "note_en": "Levites carry Ark on poles; David dances with trumpets & sacrifices", "note_tc": "利未人抬約櫃、大衛吹角跳舞獻祭，安放於帳幕（6:12–17）"},
            ],
            "routes": [
                {"style": "secondary", "points": ["kiriath_jearim", "perez_uzzah", "obed_edom"]},
                {"style": "primary", "points": ["obed_edom", "jerusalem"]},
            ],
            "legend": [
                {"style": "secondary", "en": "First Attempt on New Cart (Halted at Perez-uzzah)", "tc": "首次新車運送（止於毗列斯烏撒）"},
                {"style": "primary", "en": "Second Procession Carried by Levites into Zion", "tc": "三個月後利未人肩抬歡慶入錫安"},
            ],
        },

        # A3. Elijah's Final Farewell Journey to the Jordan (2 Kgs 2:1-15)
        {
            "id": "012_002_006", "volume": "Vol 4: Prophets & Exiles", "book": 12, "chapter": 2, "verse": 6,
            "bounds": {"lon_min": 35.05, "lon_max": 35.85, "lat_min": 31.70, "lat_max": 32.16},
            "title_en": "ELIJAH’S FINAL JOURNEY TO THE JORDAN",
            "subtitle_en": "2 KINGS 2:1–15 · GILGAL, BETHEL, JERICHO & THE CHARIOT OF FIRE",
            "title_tc": "以利亞最後的約旦河之行",
            "subtitle_tc": "列王紀下 2:1–15 · 吉甲、伯特利、耶利哥與乘旋風升天",
            "sidebar_title_en": "THE PROPHETIC FAREWELL", "sidebar_title_tc": "先知告別四站",
            "water_labels": [{"lon": 35.50, "lat": 31.74, "en": "DEAD SEA", "tc": "死海"}],
            "region_labels": [
                {"lon": 35.18, "lat": 32.02, "en": "HILL COUNTRY OF EPHRAIM", "tc": "以法蓮山地"},
                {"lon": 35.68, "lat": 31.94, "en": "PLAINS OF MOAB", "tc": "摩押平原"},
            ],
            "stops": [
                {"place": "shiloh", "en": "Gilgal of the Hill Country", "tc": "山地吉甲", "note_en": "Elijah & Elisha depart; Elisha vows “I will not leave you” (2:1–2)", "note_tc": "以利亞與以利沙起行；以利沙立誓必不離開師父（2:1–2）"},
                {"place": "bethel", "en": "Bethel (Sons of the Prophets)", "tc": "伯特利（先知門徒）", "note_en": "Prophets warn Elisha that his master will be taken up today (2:3)", "note_tc": "先知門徒預告以利亞今日將被接升天（2:3）"},
                {"place": "jericho", "en": "Jericho", "tc": "耶利哥", "note_en": "Fifty prophets watch from afar as the two walk toward the Jordan (2:4–7)", "note_tc": "五十位先知門徒遠遠觀看二人步向約旦河（2:4–7）"},
                {"place": "elijah_jordan", "en": "Jordan Crossing & East Bank", "tc": "約旦河分水與河東升天處", "note_en": "Elijah parts the Jordan, ascends in a whirlwind; Elisha receives double portion", "note_tc": "以利亞打水分河、乘火車火馬升天；以利沙得雙倍感動（2:8–15）"},
            ],
            "routes": [
                {"style": "primary", "points": ["shiloh", "bethel", "jericho", "elijah_jordan"]},
                {"style": "return", "points": ["elijah_jordan", "jericho"]},
            ],
            "legend": [
                {"style": "primary", "en": "Elijah & Elisha’s Final Four-Stop Walk", "tc": "以利亞與以利沙最後四站行程"},
                {"style": "return", "en": "Elisha’s Return with Elijah’s Cloak (2 Kgs 2:14–15)", "tc": "以利沙披外衣分水返回耶利哥"},
            ],
        },

        # A4. Naaman's Journey from Damascus to the Jordan (2 Kgs 5:1-19)
        {
            "id": "012_005_001", "volume": "Vol 4: Prophets & Exiles", "book": 12, "chapter": 5, "verse": 1,
            "bounds": {"lon_min": 34.75, "lon_max": 36.70, "lat_min": 32.00, "lat_max": 33.78},
            "title_en": "NAAMAN’S JOURNEY FROM DAMASCUS TO THE JORDAN",
            "subtitle_en": "2 KINGS 5:1–19 · ARAMEAN COMMANDER HEALED BY HUMBLE OBEDIENCE",
            "title_tc": "乃縵從大馬士革赴約旦河蒙醫之路",
            "subtitle_tc": "列王紀下 5:1–19 · 亞蘭元帥謙卑順服、七次沐浴得潔淨",
            "sidebar_title_en": "PATH TO HEALING", "sidebar_title_tc": "蒙醫與歸信行程",
            "region_labels": [
                {"lon": 36.00, "lat": 33.15, "en": "ARAM-DAMASCUS", "tc": "亞蘭大馬士革"},
                {"lon": 35.10, "lat": 32.45, "en": "KINGDOM OF ISRAEL", "tc": "北國以色列"},
            ],
            "stops": [
                {"place": "damascus", "en": "Damascus (Royal Court of Aram)", "tc": "大馬士革（亞蘭王宮）", "note_en": "Israelite servant girl points leprous commander Naaman to Elisha (5:1–5)", "note_tc": "以色列小婢見證先知大能；乃縵攜王信與金銀起行（5:1–5）"},
                {"place": "samaria", "en": "Samaria (King of Israel’s Palace)", "tc": "撒馬利亞（以色列王宮）", "note_en": "King tears his clothes in panic; Elisha sends word: “Let him come to me” (5:6–8)", "note_tc": "以色列王撕衣驚惶；以利沙傳話請乃縵來見（5:6–8）"},
                {"place": "dothan", "en": "Elisha’s Doorway (Hill Country)", "tc": "以利沙門前", "note_en": "Elisha’s messenger says “Wash seven times in the Jordan”; servants calm Naaman’s pride", "note_tc": "先知遣使吩咐往約旦河沐浴七次，僕人勸服乃縵放下驕傲（5:9–13）"},
                {"place": "aenon", "en": "Jordan River (Seven Dippings)", "tc": "約旦河（沐浴七次得潔淨）", "note_en": "Naaman dips seven times; his skin is restored like a young boy’s (5:14)", "note_tc": "乃縵下水七次，大麻風完全潔淨如小童之肉（5:14）"},
            ],
            "routes": [
                {"style": "primary", "points": ["damascus", "hazor", "samaria", "dothan", "aenon"]},
                {"style": "return", "points": ["aenon", "dothan", "hazor", "damascus"]},
            ],
            "legend": [
                {"style": "primary", "en": "Naaman’s Chariot Journey Seeking Healing", "tc": "乃縵率車馬尋求醫治之路"},
                {"style": "return", "en": "Return to Damascus Confessing Yahweh (5:15–19)", "tc": "認信耶和華後返回大馬士革（5:15–19）"},
            ],
        },

        # A5. Journey of the Magi from the East & Mary's Visit to Elizabeth (Matt 2:1-12; Luke 1:39-56)
        {
            "id": "040_002_002", "volume": "Vol 6: Ministry of Jesus", "book": 40, "chapter": 2, "verse": 2,
            "bounds": {"lon_min": 33.8, "lon_max": 49.5, "lat_min": 29.8, "lat_max": 37.6},
            "title_en": "JOURNEY OF THE MAGI & MARY’S VISITATION",
            "subtitle_en": "MATTHEW 2:1–12 & LUKE 1:39–56 · FROM PARTHIA/BABYLON TO BETHLEHEM",
            "title_tc": "東方博士朝聖與馬利亞探訪以利沙伯",
            "subtitle_tc": "馬太福音 2:1–12 與路加福音 1:39–56 · 隨星遠赴伯利恆朝拜聖嬰",
            "sidebar_title_en": "NATIVITY JOURNEYS", "sidebar_title_tc": "降生時期重要旅程",
            "water_labels": [{"lon": 34.4, "lat": 34.0, "en": "MEDITERRANEAN SEA", "tc": "地中海"}],
            "region_labels": [
                {"lon": 43.0, "lat": 34.8, "en": "MESOPOTAMIA / PARTHIAN EAST", "tc": "美索不達米亞／東方波斯"},
                {"lon": 39.5, "lat": 31.6, "en": "SYRIAN DESERT", "tc": "敘利亞大漠"},
            ],
            "stops": [
                {"place": "shushan", "en": "Parthia / Persia (Susa–Ecbatana)", "tc": "東方波斯／帕提亞（書珊）", "note_en": "Magi observe the Messiah’s rising star in the East (Matt 2:2)", "note_tc": "東方星象博士看見君王之星起行西行（太 2:2）"},
                {"place": "babylon", "en": "Babylon / Ctesiphon", "tc": "巴比倫／泰西封", "note_en": "Ancient center of Jewish exile & astronomical scholarship", "note_tc": "猶太流散社群與古代天文學重鎮"},
                {"place": "damascus", "en": "Damascus (Fertile Crescent Arc)", "tc": "大馬士革（肥沃月彎大道）", "note_en": "Caravan highway descending south toward Judea", "note_tc": "沿商隊大道南下進入猶大地"},
                {"place": "nazareth", "en": "Nazareth (Mary’s Departure)", "tc": "拿撒勒（馬利亞起行）", "note_en": "After Gabriel’s Annunciation, Mary hurries to Judah’s hill country (Luke 1:39)", "note_tc": "領受天使報喜後急赴猶大山地探訪親戚（路 1:39）"},
                {"place": "jerusalem", "en": "Jerusalem (Herod’s Court)", "tc": "耶路撒冷（希律王宮）", "note_en": "Scribes cite Micah 5:2 confirming Messiah’s birth in Bethlehem (Matt 2:4–6)", "note_tc": "文士引彌迦書 5:2 指出基督生於伯利恆（太 2:4–6）"},
                {"place": "bethlehem", "en": "Bethlehem & Hill Country (Ein Karem)", "tc": "伯利恆與猶大山地（隱卡林）", "note_en": "Magi present gold, frankincense & myrrh; warned in dream to return another way", "note_tc": "博士獻黃金乳香沒藥；夢中蒙示改道東返（太 2:11–12）"},
            ],
            "routes": [
                {"style": "primary", "points": ["shushan", "babylon", "carchemish", "damascus", "jerusalem", "bethlehem"]},
                {"style": "return", "points": ["bethlehem", "petra", "tadmor", "babylon"]},
                {"style": "secondary", "points": ["nazareth", "ein_karem"]},
            ],
            "legend": [
                {"style": "primary", "en": "Magi’s Westward Caravan from the East", "tc": "東方博士西行朝聖路線"},
                {"style": "return", "en": "Magi’s Alternate Return Bypassing Herod (2:12)", "tc": "博士避開希律改道東返（太 2:12）"},
                {"style": "secondary", "en": "Mary’s Visitation: Nazareth to Judah (Luke 1:39)", "tc": "馬利亞南下探訪以利沙伯（路 1:39）"},
            ],
        },

        # A6. Ethiopian Eunuch's Pilgrimage from Cush to Jerusalem (Acts 8:26-40)
        {
            "id": "044_008_027", "volume": "Vol 7: Acts & Early Church", "book": 44, "chapter": 8, "verse": 27,
            "bounds": {"lon_min": 28.0, "lon_max": 40.5, "lat_min": 15.8, "lat_max": 33.2},
            "title_en": "ETHIOPIAN EUNUCH’S PILGRIMAGE FROM CUSH TO JERUSALEM",
            "subtitle_en": "ACTS 8:26–40 · THE GOSPEL REACHES AFRICA ALONG THE NILE & GAZA ROAD",
            "title_tc": "衣索匹亞太監從古實赴耶路撒冷朝聖",
            "subtitle_tc": "使徒行傳 8:26–40 · 福音藉非洲重臣傳回尼羅河上游",
            "sidebar_title_en": "AFRICA’S FIRST CONVERT", "sidebar_title_tc": "非洲福音首站",
            "water_labels": [
                {"lon": 31.2, "lat": 32.3, "en": "MEDITERRANEAN SEA", "tc": "地中海"},
                {"lon": 37.8, "lat": 22.5, "en": "RED SEA", "tc": "紅海"},
            ],
            "region_labels": [
                {"lon": 30.8, "lat": 26.8, "en": "EGYPT (NILE VALLEY)", "tc": "埃及（尼羅河谷）"},
                {"lon": 32.8, "lat": 18.2, "en": "KINGDOM OF CUSH (MEROË)", "tc": "古實王國（麥羅埃）"},
            ],
            "stops": [
                {"place": "meroe", "en": "Meroë (Capital of Candace)", "tc": "麥羅埃（干大基女王首都）", "note_en": "Royal treasurer of Cush begins an epic 2,000+ km pilgrimage to worship Yahweh", "note_tc": "古實女王總管銀庫大臣啟程逾兩千公里朝聖（8:27）"},
                {"place": "napata", "en": "Napata (Nubian Nile)", "tc": "拿帕塔（努比亞尼羅河）", "note_en": "Ancient Nubian trade & caravan hub along the Nile", "note_tc": "尼羅河上游努比亞重要商旅樞紐"},
                {"place": "syene", "en": "Syene (Aswan Border)", "tc": "色弗尼（亞斯文邊界）", "note_en": "Southern gateway into Roman Egypt (Ezek 29:10)", "note_tc": "進入羅馬埃及行省之南疆關口"},
                {"place": "memphis", "en": "Memphis (Lower Egypt)", "tc": "孟斐斯（下埃及）", "note_en": "Joins coastal Via Maris caravan road toward Judea", "note_tc": "轉入沿海大道前往猶大地"},
                {"place": "jerusalem", "en": "Jerusalem (Temple Worship)", "tc": "耶路撒冷（聖殿敬拜）", "note_en": "Worships at Jerusalem and acquires a scroll of Isaiah (8:27–28)", "note_tc": "於聖殿敬拜並攜《以賽亞書》書卷返程（8:27–28）"},
                {"place": "gaza", "en": "Gaza Desert Road (Baptism)", "tc": "迦薩曠野路（受洗歸主）", "note_en": "Philip explains Isaiah 53, baptizes the official; he goes on his way rejoicing (8:35–39)", "note_tc": "腓利講解以賽亞書 53 章並施洗，太監歡歡喜喜回國（8:35–39）"},
            ],
            "routes": [
                {"style": "primary", "points": ["meroe", "napata", "syene", "thebes", "memphis", "gaza", "jerusalem"]},
                {"style": "return", "points": ["jerusalem", "gaza", "memphis", "syene", "meroe"]},
            ],
            "legend": [
                {"style": "primary", "en": "Pilgrimage North to Worship in Jerusalem", "tc": "北上耶路撒冷朝聖路線"},
                {"style": "return", "en": "Joyful Return Bearing the Gospel to Cush (8:39)", "tc": "受洗後歡喜攜福音歸回古實（8:39）"},
            ],
        },

        # A7. The Jerusalem Council & Famine-Relief Journeys (Acts 11:27-30; 15:1-35)
        {
            "id": "044_015_002", "volume": "Vol 7: Acts & Early Church", "book": 44, "chapter": 15, "verse": 2,
            "bounds": {"lon_min": 33.8, "lon_max": 37.3, "lat_min": 31.35, "lat_max": 36.65},
            "title_en": "THE JERUSALEM COUNCIL & FAMINE-RELIEF JOURNEYS",
            "subtitle_en": "ACTS 11:27–30 & 15:1–35 · ANTIOCH TO JERUSALEM & THE LETTER OF GRACE",
            "title_tc": "耶路撒冷大會與慈惠捐助之行",
            "subtitle_tc": "使徒行傳 11:27–30 與 15:1–35 · 安提阿赴京確認外邦人因恩得救",
            "sidebar_title_en": "DELEGATION ROUTE", "sidebar_title_tc": "代表團往返各站",
            "water_labels": [{"lon": 34.4, "lat": 33.8, "en": "MEDITERRANEAN SEA", "tc": "地中海"}],
            "region_labels": [
                {"lon": 36.4, "lat": 35.1, "en": "SYRIA", "tc": "敘利亞"},
                {"lon": 35.6, "lat": 33.9, "en": "PHOENICIA", "tc": "腓尼基"},
                {"lon": 35.3, "lat": 32.3, "en": "SAMARIA", "tc": "撒馬利亞"},
            ],
            "stops": [
                {"place": "antioch_syria", "en": "Antioch of Syria", "tc": "敘利亞安提阿", "note_en": "Sends famine relief (11:29) and later appoints Paul & Barnabas for the Council (15:2)", "note_tc": "先差捐助饑荒（11:29），後派保羅巴拿巴赴會（15:2）"},
                {"place": "sidon", "en": "Phoenicia (Sidon & Tyre)", "tc": "腓尼基（西頓與推羅）", "note_en": "Delegates report Gentile conversions, bringing great joy to all believers (15:3)", "note_tc": "沿途述說外邦人歸主見證，令眾弟兄大得喜樂（15:3）"},
                {"place": "samaria", "en": "Samaria", "tc": "撒馬利亞", "note_en": "Churches planted by Philip celebrate God’s expanding grace (15:3)", "note_tc": "腓利所植教會同慶外邦人蒙恩（15:3）"},
                {"place": "jerusalem", "en": "Jerusalem (Apostolic Council, c. 49 AD)", "tc": "耶路撒冷（使徒大會，主後約 49 年）", "note_en": "Peter, Paul, Barnabas & James affirm salvation by grace alone without circumcision (15:6–29)", "note_tc": "彼得、保羅與雅各共議，確立外邦信徒因恩得救毋須割禮（15:6–29）"},
            ],
            "routes": [
                {"style": "primary", "points": ["antioch_syria", "sidon", "tyre", "samaria", "jerusalem"]},
                {"style": "return", "points": ["jerusalem", "caesarea_maritima", "tyre", "antioch_syria"]},
            ],
            "legend": [
                {"style": "primary", "en": "Paul & Barnabas South to Jerusalem (Acts 15:2–4)", "tc": "保羅與巴拿巴南下赴耶路撒冷（15:2–4）"},
                {"style": "return", "en": "Return with Judas, Silas & Council Letter (15:22–31)", "tc": "偕猶大、西拉攜大會公函返回安提阿（15:22–31）"},
            ],
        },

        # A8. Apollos's Ministry Journey: Alexandria, Ephesus & Corinth (Acts 18:24-19:1)
        {
            "id": "044_018_024", "volume": "Vol 7: Acts & Early Church", "book": 44, "chapter": 18, "verse": 24,
            "bounds": {"lon_min": 21.5, "lon_max": 32.0, "lat_min": 30.2, "lat_max": 39.2},
            "title_en": "APOLLOS’S MINISTRY: ALEXANDRIA, EPHESUS & CORINTH",
            "subtitle_en": "ACTS 18:24–19:1 · ELOQUENT ALEXANDRIAN TEACHER MENTORED FOR ACHAIA",
            "title_tc": "亞波羅的宣教行程：亞歷山大、以弗所與哥林多",
            "subtitle_tc": "使徒行傳 18:24–19:1 · 精通聖經的教師受教於百基拉亞居拉並往亞該亞",
            "sidebar_title_en": "APOLLOS’S ROUTE", "sidebar_title_tc": "亞波羅事奉路線",
            "water_labels": [
                {"lon": 25.0, "lat": 37.2, "en": "AEGEAN SEA", "tc": "愛琴海"},
                {"lon": 26.8, "lat": 33.2, "en": "MEDITERRANEAN SEA", "tc": "地中海"},
            ],
            "region_labels": [
                {"lon": 29.8, "lat": 30.6, "en": "EGYPT", "tc": "埃及"},
                {"lon": 28.8, "lat": 38.4, "en": "ASIA", "tc": "亞細亞"},
                {"lon": 22.8, "lat": 38.5, "en": "ACHAIA (GREECE)", "tc": "亞該亞（希臘）"},
            ],
            "stops": [
                {"place": "alexandria", "en": "Alexandria (Native City)", "tc": "亞歷山大城（故鄉）", "note_en": "Eloquent Jewish scholar mighty in the Scriptures (Acts 18:24)", "note_tc": "有學問、極精熟聖經的猶太學者故鄉（18:24）"},
                {"place": "ephesus", "en": "Ephesus (Instructed by Priscilla & Aquila)", "tc": "以弗所（百基拉、亞居拉指正）", "note_en": "Taught boldly in synagogue; Priscilla & Aquila explain the Way of God more accurately (18:26)", "note_tc": "於會堂大膽講道；百基拉與亞居拉更準確講解神的道（18:26）"},
                {"place": "corinth", "en": "Corinth (Watering Paul’s Planting)", "tc": "哥林多（澆灌保羅所栽）", "note_en": "Carries letter of commendation; powerfully proves Jesus is Messiah (18:27–28; 1 Cor 3:6)", "note_tc": "攜推薦信渡海牧養，有力證明耶穌是基督（18:27–28；林前 3:6）"},
                {"place": "crete_center", "en": "Crete (Later Mission with Zenas)", "tc": "革哩底島（日後與西納同行）", "note_en": "Later commended by Paul to Titus for ongoing Mediterranean mission (Titus 3:13)", "note_tc": "日後保羅致提多書囑咐妥善送行亞波羅（多 3:13）"},
            ],
            "routes": [
                {"style": "sea", "points": ["alexandria", "rhodes", "ephesus"]},
                {"style": "primary", "points": ["ephesus", "corinth"]},
                {"style": "secondary", "points": ["ephesus", "crete_center"]},
            ],
            "legend": [
                {"style": "sea", "en": "Voyage from Alexandria to Ephesus", "tc": "從亞歷山大城航海至以弗所"},
                {"style": "primary", "en": "Cross-Aegean Mission to Corinth (Acts 18:27)", "tc": "渡愛琴海赴哥林多牧養（18:27）"},
                {"style": "secondary", "en": "Later Ministry Passing Crete (Titus 3:13)", "tc": "日後途經革哩底島（多 3:13）"},
            ],
        },

        # A9. Paul's Collection & Pastoral Couriers: Titus & Epaphroditus (2 Cor 7-8; Phil 2:25-30)
        {
            "id": "047_007_006", "volume": "Vol 8: Epistles & Revelation", "book": 47, "chapter": 7, "verse": 6,
            "bounds": {"lon_min": 11.2, "lon_max": 29.2, "lat_min": 36.8, "lat_max": 44.2},
            "title_en": "PAUL’S PASTORAL COURIERS: TITUS & EPAPHRODITUS",
            "subtitle_en": "2 CORINTHIANS 7–8 & PHILIPPIANS 2:25–30 · RECONCILIATION, COLLECTION & CARE",
            "title_tc": "保羅的牧養使者：提多與以巴弗提之行",
            "subtitle_tc": "哥林多後書 7–8 與腓立比書 2:25–30 · 和好書信、慈惠捐款與愛心送暖",
            "sidebar_title_en": "KEY COURIER MISSIONS", "sidebar_title_tc": "同工奔走要站",
            "water_labels": [
                {"lon": 17.5, "lat": 39.2, "en": "ADRIATIC / IONIAN SEA", "tc": "亞得里亞／愛奧尼亞海"},
                {"lon": 25.0, "lat": 38.8, "en": "AEGEAN SEA", "tc": "愛琴海"},
            ],
            "region_labels": [
                {"lon": 22.8, "lat": 41.2, "en": "MACEDONIA", "tc": "馬其頓"},
                {"lon": 16.5, "lat": 43.2, "en": "DALMATIA", "tc": "達馬太"},
            ],
            "stops": [
                {"place": "ephesus", "en": "Ephesus (Severe Letter Sent)", "tc": "以弗所（寄出流淚信）", "note_en": "Paul dispatches Titus to Corinth to heal division & organize Jerusalem relief", "note_tc": "保羅差遣提多赴哥林多促成和好並籌備捐獻"},
                {"place": "troas", "en": "Troas (Anxious Waiting)", "tc": "特羅亞（切盼提多音訊）", "note_en": "Paul has no rest in spirit not finding Titus, and crosses to Macedonia (2 Cor 2:12–13)", "note_tc": "保羅未見提多心裡不安，遂渡海赴馬其頓（林後 2:12–13）"},
                {"place": "philippi", "en": "Philippi (Titus’s Report & Epaphroditus’s Home)", "tc": "腓立比（提多報佳音／以巴弗提起行）", "note_en": "Titus brings joyful news (2 Cor 7:6); later Philippi sends Epaphroditus to Rome (Phil 2:25)", "note_tc": "提多帶來哥林多悔改佳音；日後腓立比差以巴弗提赴羅馬送款"},
                {"place": "corinth", "en": "Corinth (2 Corinthians Delivered)", "tc": "哥林多（送達哥林多後書）", "note_en": "Titus returns carrying 2 Corinthians to complete the generous collection (2 Cor 8:16–24)", "note_tc": "提多攜《哥林多後書》重返，完成耶路撒冷捐助（林後 8:16–24）"},
                {"place": "rome", "en": "Rome (Epaphroditus’s Sacrificial Care)", "tc": "羅馬（以巴弗提病危服事）", "note_en": "Epaphroditus nearly dies serving imprisoned Paul, then carries Philippians home (Phil 2:25–30)", "note_tc": "以巴弗提服事囚中保羅幾近病逝，痊癒後攜《腓立比書》返鄉"},
                {"place": "dalmatia", "en": "Dalmatia (Titus’s Later Mission)", "tc": "達馬太（提多後期宣教）", "note_en": "Titus later extends gospel ministry up the Adriatic coast (2 Tim 4:10)", "note_tc": "提多後期沿亞得里亞海岸拓展福音（提後 4:10）"},
            ],
            "routes": [
                {"style": "primary", "points": ["ephesus", "corinth", "philippi", "corinth"]},
                {"style": "secondary", "points": ["philippi", "thessalonica", "rome"]},
                {"style": "return", "points": ["rome", "philippi"]},
                {"style": "sea", "points": ["rome", "dalmatia"]},
            ],
            "legend": [
                {"style": "primary", "en": "Titus’s Reconciliation & Collection Circuit (2 Cor 7–8)", "tc": "提多促成和好與募捐路線（林後 7–8）"},
                {"style": "secondary", "en": "Epaphroditus: Philippi to Rome (Via Egnatia)", "tc": "以巴弗提由腓立比赴羅馬送暖"},
                {"style": "return", "en": "Epaphroditus Returning with Philippians", "tc": "以巴弗提攜《腓立比書》返鄉"},
            ],
        },

        # A10. Barnabas & John Mark's Mission to Cyprus (Acts 15:39)
        {
            "id": "044_015_039", "volume": "Vol 7: Acts & Early Church", "book": 44, "chapter": 15, "verse": 39,
            "bounds": {"lon_min": 31.6, "lon_max": 37.0, "lat_min": 34.1, "lat_max": 37.1},
            "title_en": "BARNABAS & JOHN MARK’S MISSION TO CYPRUS",
            "subtitle_en": "ACTS 15:36–41 · TWO MISSION TEAMS MULTIPLYING THE GOSPEL (c. 49 AD)",
            "title_tc": "巴拿巴與馬可重訪居比路宣教",
            "subtitle_tc": "使徒行傳 15:36–41 · 宣教團隊分頭並進，馬可獲挽回造就（主後約 49 年）",
            "sidebar_title_en": "CYPRUS & SYRIA MISSION", "sidebar_title_tc": "居比路重訪各站",
            "water_labels": [{"lon": 34.7, "lat": 34.6, "en": "MEDITERRANEAN SEA", "tc": "地中海"}],
            "region_labels": [
                {"lon": 33.2, "lat": 35.1, "en": "CYPRUS (BARNABAS’S HOMELAND)", "tc": "居比路（巴拿巴故鄉）"},
                {"lon": 35.3, "lat": 36.8, "en": "CILICIA", "tc": "基利家"},
            ],
            "stops": [
                {"place": "antioch_syria", "en": "Antioch of Syria (Two Teams Formed)", "tc": "敘利亞安提阿（分組出發）", "note_en": "After sharp disagreement over Mark, Barnabas sails for Cyprus while Paul heads overland (15:39–40)", "note_tc": "因馬可意見分歧，巴拿巴帶馬可往居比路，保羅攜西拉走陸路（15:39–40）"},
                {"place": "seleucia", "en": "Seleucia Pieria (Port)", "tc": "西流基（海港）", "note_en": "Barnabas & John Mark embark across the sea to Cyprus", "note_tc": "巴拿巴與馬可由西流基揚帆渡海"},
                {"place": "salamis", "en": "Salamis (Eastern Cyprus)", "tc": "撒拉米（居比路東岸）", "note_en": "Strengthening synagogues & young churches planted on the first journey", "note_tc": "堅固首次旅程於東岸會堂所建立的信徒"},
                {"place": "paphos", "en": "Paphos (Western Capital)", "tc": "帕弗（西岸省會）", "note_en": "Mentored by Barnabas, John Mark matures into a treasured gospel coworker (2 Tim 4:11)", "note_tc": "在巴拿巴扶持下，馬可成長為保羅晚年稱許的寶貴同工（提後 4:11）"},
                {"place": "tarsus", "en": "Tarsus (Paul & Silas Overland)", "tc": "大數（保羅與西拉陸路）", "note_en": "Meanwhile Paul & Silas travel through Syria & Cilicia strengthening churches (15:41)", "note_tc": "同時保羅與西拉經敘利亞、基利家堅固眾教會（15:41）"},
            ],
            "routes": [
                {"style": "sea", "points": ["antioch_syria", "seleucia", "salamis"]},
                {"style": "primary", "points": ["salamis", "paphos"]},
                {"style": "secondary", "points": ["antioch_syria", "tarsus"]},
            ],
            "legend": [
                {"style": "sea", "en": "Barnabas & Mark Sailing to Cyprus (Acts 15:39)", "tc": "巴拿巴與馬可航海往居比路（15:39）"},
                {"style": "primary", "en": "Overland Ministry Across Cyprus", "tc": "居比路島內牧養路線"},
                {"style": "secondary", "en": "Parallel Team: Paul & Silas Through Cilicia (15:41)", "tc": "同步路線：保羅與西拉往基利家（15:41）"},
            ],
        },

        # =====================================================================
        # PRIORITY B — 4 SECONDARY / LOCAL-SCALE JOURNEYS
        # =====================================================================

        # B1. Israel's Covenant Renewal March to Mount Ebal & Gerizim (Josh 8:30-35)
        {
            "id": "006_008_030", "volume": "Vol 2: Exodus & Conquest", "book": 6, "chapter": 8, "verse": 30,
            "bounds": {"lon_min": 34.92, "lon_max": 35.72, "lat_min": 31.78, "lat_max": 32.36},
            "title_en": "COVENANT RENEWAL MARCH TO EBAL & GERIZIM",
            "subtitle_en": "JOSHUA 8:30–35 · GILGAL & AI NORTH TO SHECHEM’S NATURAL AMPHITHEATER",
            "title_tc": "以色列赴以巴路山與基利心山重申聖約",
            "subtitle_tc": "約書亞記 8:30–35 · 攻取艾城後北上示劍山谷宣讀律法祝福與咒詛",
            "sidebar_title_en": "COVENANT PILGRIMAGE", "sidebar_title_tc": "重申聖約路線",
            "region_labels": [
                {"lon": 35.12, "lat": 32.12, "en": "CENTRAL HILL COUNTRY", "tc": "中央山地"},
                {"lon": 35.56, "lat": 32.02, "en": "JORDAN VALLEY", "tc": "約旦河谷"},
            ],
            "stops": [
                {"place": "gilgal", "en": "Gilgal (Base Camp)", "tc": "吉甲（大本營）", "note_en": "Israel’s covenant base camp by the Jordan", "note_tc": "以色列過約旦河後之大本營"},
                {"place": "ai", "en": "Ai & Bethel Ridge", "tc": "艾城與伯特利山嶺", "note_en": "After victory at Ai, Joshua obeys Moses’ command in Deut 27", "note_tc": "勝過艾城後，約書亞遵照申命記 27 章吩咐北上"},
                {"place": "shiloh", "en": "Shiloh (Ridge Road)", "tc": "示羅（山地脊道）", "note_en": "Marching north through the heart of Ephraim toward Shechem", "note_tc": "沿中央脊道北行穿過以法蓮腹地"},
                {"place": "gerizim", "en": "Mount Gerizim (Six Tribes: Blessings)", "tc": "基利心山（六支派：祝福）", "note_en": "Simeon, Levi, Judah, Issachar, Joseph & Benjamin stand on south slope", "note_tc": "西緬、利未、猶大、以薩迦、約瑟、便雅憫立於南山宣告祝福"},
                {"place": "ebal", "en": "Mount Ebal (Altar & Six Tribes: Curses)", "tc": "以巴路山（築壇與六支派：咒詛）", "note_en": "Joshua builds an uncut-stone altar and reads every word of Torah aloud (8:30–35)", "note_tc": "約書亞築未鑿石壇、抄寫律法並向全會眾宣讀（8:30–35）"},
            ],
            "routes": [
                {"style": "primary", "points": ["gilgal", "ai", "shiloh", "gerizim", "ebal"]},
                {"style": "return", "points": ["ebal", "shiloh", "gilgal"]},
            ],
            "legend": [
                {"style": "primary", "en": "Covenant Renewal March to Shechem Valley", "tc": "全會眾北上示劍山谷重申聖約"},
                {"style": "return", "en": "Return to Gilgal Base Camp", "tc": "禮成後返回吉甲大本營"},
            ],
        },

        # B2. Saul's Night Trek to the Medium of En-dor (1 Sam 28:4-25)
        {
            "id": "009_028_007", "volume": "Vol 3: Judges & Monarchy", "book": 9, "chapter": 28, "verse": 7,
            "bounds": {"lon_min": 35.12, "lon_max": 35.65, "lat_min": 32.42, "lat_max": 32.72},
            "title_en": "SAUL’S NIGHT TREK TO THE MEDIUM OF EN-DOR",
            "subtitle_en": "1 SAMUEL 28:4–25 · DESPERATE MIDNIGHT JOURNEY PAST PHILISTINE LINES",
            "title_tc": "掃羅深夜潛行隱多珥求問交鬼婦人",
            "subtitle_tc": "撒母耳記上 28:4–25 · 決戰前夕繞過非利士營盤的絕望夜行",
            "sidebar_title_en": "EVE OF MOUNT GILBOA", "sidebar_title_tc": "基利波決戰前夜",
            "region_labels": [
                {"lon": 35.24, "lat": 32.57, "en": "JEZREEL VALLEY", "tc": "耶斯列平原"},
                {"lon": 35.53, "lat": 32.56, "en": "HAROD VALLEY", "tc": "哈律谷"},
            ],
            "stops": [
                {"place": "mount_gilboa", "en": "Mount Gilboa (Saul’s Camp)", "tc": "基利波山（掃羅軍營）", "note_en": "Terrified before the Philistine host and receiving no answer from God, Saul disguises himself (28:5–8)", "note_tc": "見非利士大軍懼怕且求問無果，掃羅改裝夜行（28:5–8）"},
                {"place": "shunem", "en": "Shunem (Philistine Camp — Bypassed)", "tc": "書念（非利士營盤——繞道避開）", "note_en": "Philistine army encamps on the Hill of Moreh directly between Saul and En-dor (28:4)", "note_tc": "非利士人紮營摩利岡南麓，阻隔在掃羅與隱多珥之間（28:4）"},
                {"place": "endor", "en": "En-dor (Medium’s House)", "tc": "隱多珥（交鬼婦人處）", "note_en": "Samuel’s spirit announces judgment: tomorrow Saul & his sons will fall (28:15–19)", "note_tc": "撒母耳宣告審判：明日掃羅與眾子必陣亡（28:15–19）"},
                {"place": "beth_shan", "en": "Beth-shan (Next Day’s Tragic End)", "tc": "伯善（翌日慘敗）", "note_en": "After Gilboa’s defeat, Philistines fasten Saul’s body to Beth-shan’s wall (31:10)", "note_tc": "翌日基利波戰敗，非利士人將掃羅屍身釘於伯善城牆（31:10）"},
            ],
            "routes": [
                {"style": "primary", "points": ["mount_gilboa", (35.46, 32.58), "endor"]},
                {"style": "return", "points": ["endor", (35.47, 32.56), "mount_gilboa"]},
            ],
            "legend": [
                {"style": "primary", "en": "Saul’s Disguised Night Detour East of Shunem", "tc": "掃羅深夜改裝繞過書念敵營赴隱多珥"},
                {"style": "return", "en": "Exhausted Pre-Dawn Return to Gilboa (28:25)", "tc": "黎明前身心俱疲返回基利波營（28:25）"},
            ],
        },

        # B3. Nehemiah's Arrival, Night Inspection & Wall Builders of Judah (Neh 2:11-16; ch. 3)
        {
            "id": "016_002_011", "volume": "Vol 4: Prophets & Exiles", "book": 16, "chapter": 2, "verse": 11,
            "bounds": {"lon_min": 34.88, "lon_max": 35.60, "lat_min": 31.54, "lat_max": 31.98},
            "title_en": "NEHEMIAH’S NIGHT INSPECTION & WALL BUILDERS OF JUDAH",
            "subtitle_en": "NEHEMIAH 2:11–3:32 · JUDEAN TOWNS CONVERGING TO REBUILD JERUSALEM IN 52 DAYS",
            "title_tc": "尼希米夜巡城牆與猶大各地修牆同工",
            "subtitle_tc": "尼希米記 2:11–3:32 · 猶大城邑齊赴耶路撒冷五十二日重築聖城",
            "sidebar_title_en": "BUILDERS OF NEHEMIAH 3", "sidebar_title_tc": "尼希米記三章修牆各城",
            "region_labels": [
                {"lon": 35.06, "lat": 31.66, "en": "PROVINCE OF YEHUD", "tc": "波斯猶大省"},
                {"lon": 35.46, "lat": 31.78, "en": "JUDEAN WILDERNESS", "tc": "猶大曠野"},
            ],
            "stops": [
                {"place": "jerusalem", "en": "Jerusalem (Midnight Wall Inspection)", "tc": "耶路撒冷（深夜巡視城牆）", "note_en": "Nehemiah inspects Valley Gate → Jackal Well → Dung Gate → Fountain Gate → King’s Pool (2:13–15)", "note_tc": "尼希米夜巡谷門、野狗井、糞廠門、泉門至王池（2:13–15）"},
                {"place": "jericho", "en": "Men of Jericho (Neh 3:2)", "tc": "耶利哥人（尼 3:2）", "note_en": "Rebuilt beside High Priest Eliashib near the Sheep Gate", "note_tc": "緊鄰大祭司以利亞實修造羊門一帶"},
                {"place": "mizpah", "en": "Mizpah & Gibeon (Neh 3:7, 15)", "tc": "米斯巴與基遍人（尼 3:7、15）", "note_en": "Northern district rulers & builders repaired Broad Wall & Fountain Gate", "note_tc": "北方管理區領袖與百姓修築寬牆與泉門"},
                {"place": "zanoah", "en": "Zanoah (Neh 3:13)", "tc": "撒挪亞居民（尼 3:13）", "note_en": "Repaired the Valley Gate and 1,000 cubits to the Dung Gate", "note_tc": "修造谷門並築牆一千肘直抵糞廠門"},
                {"place": "tekoa", "en": "Tekoites (Neh 3:5, 27)", "tc": "提哥亞人（尼 3:5、27）", "note_en": "Though their nobles refused, common Tekoites zealously repaired two sections", "note_tc": "雖貴冑不肯出力，平民仍熱心修造兩段城牆"},
                {"place": "beth_zur", "en": "Beth-zur & Keilah (Neh 3:16–18)", "tc": "伯夙與基伊拉（尼 3:16–18）", "note_en": "Southern district leaders traveled north to rebuild walls & towers", "note_tc": "南部管理區首領率眾北上修築南段城牆"},
            ],
            "routes": [
                {"style": "primary", "points": ["jericho", "jerusalem"]},
                {"style": "primary", "points": ["mizpah", "jerusalem"]},
                {"style": "primary", "points": ["zanoah", "jerusalem"]},
                {"style": "primary", "points": ["tekoa", "jerusalem"]},
                {"style": "primary", "points": ["beth_zur", "jerusalem"]},
            ],
            "legend": [
                {"style": "primary", "en": "Judean Builder Contingents Converging on Jerusalem (Neh 3)", "tc": "猶大各地修牆群體齊聚耶路撒冷（尼 3 章）"},
            ],
        },

        # B4. Twelve-Year-Old Jesus's Passover Pilgrimage to Jerusalem (Luke 2:41-51)
        {
            "id": "042_002_041", "volume": "Vol 6: Ministry of Jesus", "book": 42, "chapter": 2, "verse": 41,
            "bounds": {"lon_min": 34.75, "lon_max": 35.88, "lat_min": 31.65, "lat_max": 32.85},
            "title_en": "TWELVE-YEAR-OLD JESUS’ PASSOVER PILGRIMAGE",
            "subtitle_en": "LUKE 2:41–51 · NAZARETH TO THE TEMPLE & “IN MY FATHER’S HOUSE”",
            "title_tc": "十二歲耶穌隨父母上耶路撒冷守逾越節",
            "subtitle_tc": "路加福音 2:41–51 · 拿撒勒朝聖團赴聖殿「以我父的事為念」",
            "sidebar_title_en": "FAMILY PILGRIMAGE ROUTE", "sidebar_title_tc": "逾越節朝聖行程",
            "region_labels": [
                {"lon": 35.12, "lat": 32.56, "en": "GALILEE", "tc": "加利利"},
                {"lon": 35.16, "lat": 32.18, "en": "SAMARIA", "tc": "撒馬利亞"},
                {"lon": 35.62, "lat": 32.16, "en": "PEREA (JORDAN ROUTE)", "tc": "比利亞（河東朝聖道）"},
            ],
            "stops": [
                {"place": "nazareth", "en": "Nazareth (Annual Departure)", "tc": "拿撒勒（每年起行）", "note_en": "Joseph & Mary travel every year with kinsfolk to Jerusalem for Passover (2:41)", "note_tc": "約瑟與馬利亞每年同親友結伴上耶路撒冷守逾越節（2:41）"},
                {"place": "beth_shan", "en": "Beth-shan / Jordan Valley Route", "tc": "伯善／約旦河谷道", "note_en": "Galilean pilgrim caravans often traveled down the Jordan Valley bypassing Samaria", "note_tc": "加利利朝聖隊常經約旦河谷繞過撒馬利亞南下"},
                {"place": "jericho", "en": "Jericho (Final Ascent to Zion)", "tc": "耶利哥（最後上行錫安）", "note_en": "Pilgrims sing Songs of Ascents climbing the steep road to Jerusalem", "note_tc": "朝聖客唱著上行之詩攀登往耶路撒冷山道"},
                {"place": "jerusalem", "en": "Jerusalem Temple (Found After 3 Days)", "tc": "耶路撒冷聖殿（三日後尋見）", "note_en": "Twelve-year-old Jesus amazes teachers: “I must be in My Father’s house” (2:46–49)", "note_tc": "十二歲耶穌在聖殿與教師問答：「豈不知我應當以我父的事為念嗎？」"},
                {"place": "beeroth", "en": "Beeroth (One Day’s Journey North)", "tc": "比錄（北返一日路程）", "note_en": "Traditional first-night caravan stop where Mary & Joseph discover Jesus missing (2:44)", "note_tc": "傳統北返首夜營地，父母發覺耶穌未在同行隊中急返尋覓（2:44）"},
            ],
            "routes": [
                {"style": "primary", "points": ["nazareth", "beth_shan", "jericho", "jerusalem"]},
                {"style": "return", "points": ["jerusalem", "beeroth", "jerusalem"]},
                {"style": "secondary", "points": ["jerusalem", "beeroth", "sychar", "nazareth"]},
            ],
            "legend": [
                {"style": "primary", "en": "Galilean Passover Caravan South to Jerusalem", "tc": "加利利逾越節朝聖團南下路線"},
                {"style": "return", "en": "Mary & Joseph’s Anxious Return from Beeroth (2:45)", "tc": "父母由比錄急返耶路撒冷尋子（2:45）"},
                {"style": "secondary", "en": "Family Return Home to Nazareth (2:51)", "tc": "尋見後一家平安返回拿撒勒（2:51）"},
            ],
        },
    ]
