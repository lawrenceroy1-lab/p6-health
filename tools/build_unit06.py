"""Builds Unit 6 (Sports and Physical Fitness: Chapters 13 to 16).

Run:  python3 tools/build_unit06.py
Source: Super Work-Textbook Health and PE P.6 (answer key edition), book pages 113 to 147. Teaching text in our own words.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from checks import T  # noqa: E402
from kit import B, L, M, Q, W, X, build, sort  # noqa: E402

U = "06"
TALK = ("Talk about this with your class and T. Roy.", "คุยเรื่องนี้กับเพื่อนในห้องและครูรอย")
PE = ("Do this in the PE lesson with T. Roy. Your classmates score you: 4 = Excellent, 3 = Good, 2 = Fair, 1 = Needs improvement.", "ทำในคาบพลศึกษากับครูรอย เพื่อนจะให้คะแนน: 4 = ดีมาก 3 = ดี 2 = พอใช้ 1 = ต้องปรับปรุง")

# ------------------------------------------------------------------ CHAPTER 13
ch13 = {
    "id": "ch13", "title": "Chapter 13: Athletics", "short": "Athletics", "pages": "Book p.113 to 122",
    "learn": [
        L("Welcome", "Welcome to Unit 6: Sports and Physical Fitness!", "ยินดีต้อนรับสู่หน่วยที่ 6: กีฬาและสมรรถภาพทางกาย", page="📖 p.113", lines=[
            ("🏃 Athletics: relay race and long jump", "🏃 กรีฑา: วิ่งผลัดและกระโดดไกล"),
            ("🏐 Volleyball", "🏐 วอลเลย์บอล"),
            ("🟤 Sepak takraw", "🟤 เซปักตะกร้อ"),
            ("💪 Physical fitness tests", "💪 การทดสอบสมรรถภาพทางกาย"),
        ]),
        L("Learn", "Track and field", "ประเภทลู่และประเภทลาน", page="📖 p.115", lines=[
            ("<b>Athletics</b> (track and field) needs speed, strength and muscle endurance.", "กรีฑา (ลู่และลาน) ต้องใช้ความเร็ว ความแข็งแรง และความอดทนของกล้ามเนื้อ"),
            ("🏃 <b>Track events</b> are on the running track. The winner has the best <b>time</b>. Examples: 100-meter race, 4 × 100 meter relay.", "🏃 ประเภทลู่ แข่งบนลู่วิ่ง ตัดสินด้วยเวลา เช่น วิ่ง 100 เมตร วิ่งผลัด 4 × 100 เมตร"),
            ("🦘 <b>Field events</b> are on the field. The winner has the best <b>distance</b>. Examples: long jump, high jump, discus throw.", "🦘 ประเภทลาน แข่งในสนาม ตัดสินด้วยระยะทาง เช่น กระโดดไกล กระโดดสูง ขว้างจักร"),
        ]),
        L("Learn", "4 × 100 meter relay", "วิ่งผลัด 4 × 100 เมตร", page="📖 p.115 to 118", lines=[
            ("4 runners each run 100 meters carrying a <b>baton</b>, then pass it to the next runner. The last runner carries it over the finish line.", "นักวิ่ง 4 คน วิ่งคนละ 100 เมตรพร้อมถือไม้ผลัด แล้วส่งให้คนต่อไป คนสุดท้ายถือไม้ผ่านเส้นชัย"),
            ("✋ Pass the baton palm-up, palm-down, or open-palm (for 4 × 400 m or longer).", "✋ รับไม้แบบหงายมือ คว่ำมือ หรือแบมือ (สำหรับ 4 × 400 เมตรขึ้นไป)"),
            ("🥇 The fastest runner usually runs last.", "🥇 คนที่วิ่งเร็วที่สุดมักวิ่งเป็นคนสุดท้าย"),
            ("↪️ On the bend: lean your body toward the inside of the lane and swing your right arm wider.", "↪️ ทางโค้ง: เอนตัวเข้าหาด้านในของลู่ และแกว่งแขนขวากว้างกว่า"),
        ]),
        L("Rules", "Relay rules", "กติกาวิ่งผลัด", page="📖 p.118", lines=[
            ("The <b>exchange zone</b> is about 20 meters long.", "เขตส่งไม้ยาวประมาณ 20 เมตร"),
            ("Carry the baton in your hand. If you drop it, pick it up yourself without blocking others.", "ถือไม้ผลัดด้วยมือ ถ้าทำหล่นต้องเก็บเองโดยไม่กีดขวางผู้อื่น"),
            ("After passing, stay in your lane until the zone is clear.", "หลังส่งไม้ อยู่ในลู่ของตนจนกว่าเขตจะว่าง"),
            ("Blocking another runner means your team is disqualified. Pushing your teammate to help them go faster is not allowed.", "ถ้ากีดขวางนักวิ่งคนอื่น ทีมจะถูกตัดสิทธิ์ และห้ามผลักเพื่อนให้วิ่งเร็วขึ้น"),
        ]),
        L("Learn", "Long jump: 4 steps", "กระโดดไกล 4 ขั้นตอน", page="📖 p.119 to 120", lines=[
            ("1) <b>Run</b>: speed up little by little until you reach top speed at the board.", "1) วิ่ง: เพิ่มความเร็วทีละน้อยจนเร็วที่สุดเมื่อถึงกระดานเหยียบ"),
            ("2) <b>Jump</b>: push up hard from your ankle on the board and swing both arms forward.", "2) กระโดด: ส่งแรงจากข้อเท้าบนกระดานและเหวี่ยงแขนทั้งสองไปข้างหน้า"),
            ("3) <b>Flight</b>: use your body weight to move as far forward as you can in the air.", "3) ลอยตัว: ใช้น้ำหนักตัวพาไปข้างหน้าให้ไกลที่สุดขณะอยู่กลางอากาศ"),
            ("4) <b>Land</b>: stretch both legs forward, land on both feet, lean forward and bend your knees.", "4) ลงสู่พื้น: เหยียดขาทั้งสองไปข้างหน้า ลงด้วยเท้าทั้งสอง โน้มตัวไปข้างหน้าและงอเข่า"),
        ]),
        L("Rules", "Long jump rules", "กติกากระโดดไกล", page="📖 p.120", lines=[
            ("Distance is measured from the board line to the nearest mark your body makes in the sand.", "วัดระยะจากเส้นกระดานถึงรอยในทรายที่ใกล้ที่สุดที่ร่างกายทำไว้"),
            ("If you step past the board, it is a <b>foul</b> and the jump does not count.", "ถ้าเหยียบเลยกระดาน ถือว่าฟาวล์และไม่นับระยะ"),
            ("Your best jump is your score.", "ใช้ระยะที่ดีที่สุดเป็นคะแนน"),
        ]),
    ],
    "words": [
        W("athletics", "กรีฑา", "Running, jumping and throwing sports (track and field).", "กีฬาวิ่ง กระโดด และขว้างปา (ลู่และลาน)", "Our school has an athletics day.", "โรงเรียนของเรามีวันกรีฑา", emoji="🏃"),
        W("track", "ลู่วิ่ง", "The oval path where runners race.", "ทางวิ่งรูปวงรีที่นักวิ่งแข่งกัน", "Stay in your lane on the track.", "อยู่ในช่องวิ่งของตนบนลู่", emoji="🏟️"),
        W("baton", "ไม้ผลัด", "The stick passed between relay runners.", "ไม้ที่ส่งต่อกันระหว่างนักวิ่งผลัด", "Hold the baton tightly.", "ถือไม้ผลัดให้แน่น", emoji="🥢"),
        W("exchange zone", "เขตส่งไม้", "The area where you must pass the baton.", "พื้นที่ที่ต้องส่งไม้ผลัด", "Pass the baton inside the exchange zone.", "ส่งไม้ในเขตส่งไม้", emoji="🔁"),
        W("long jump", "กระโดดไกล", "A field event: run, jump and land in the sand as far as you can.", "กีฬาประเภทลาน วิ่ง กระโดด และลงในทรายให้ไกลที่สุด", "She won the long jump.", "เธอชนะกระโดดไกล", emoji="🦘"),
        W("foul", "ฟาวล์", "Breaking a rule, so the try does not count.", "การทำผิดกติกา ครั้งนั้นจึงไม่นับ", "Stepping past the board is a foul.", "การเหยียบเลยกระดานถือว่าฟาวล์", emoji="🚫"),
    ],
    "match": [
        M("track event", "ประเภทลู่", "judged by time", "ตัดสินด้วยเวลา"),
        M("field event", "ประเภทลาน", "judged by distance", "ตัดสินด้วยระยะทาง"),
        M("exchange zone", "เขตส่งไม้", "about 20 meters", "ประมาณ 20 เมตร"),
        M("fastest runner", "คนวิ่งเร็วที่สุด", "runs last", "วิ่งคนสุดท้าย"),
        M("foul jump", "กระโดดฟาวล์", "not recorded", "ไม่นับระยะ"),
        M("landing", "การลงสู่พื้น", "bend your knees", "งอเข่า"),
    ],
    "sort": sort(("Track or field?", "ประเภทลู่หรือลาน"), [("🏃 Track", "ลู่"), ("🦘 Field", "ลาน")], [
        ("100-meter race", "วิ่ง 100 เมตร", 0, "A running race on the track.", "แข่งวิ่งบนลู่"),
        ("Long jump", "กระโดดไกล", 1, "Judged by distance.", "ตัดสินด้วยระยะทาง"),
        ("4 × 100 meter relay", "วิ่งผลัด 4 × 100 เมตร", 0, "A running race on the track.", "แข่งวิ่งบนลู่"),
        ("High jump", "กระโดดสูง", 1, "A jumping event on the field.", "การกระโดดในสนาม"),
        ("Discus throw", "ขว้างจักร", 1, "A throwing event, judged by distance.", "การขว้าง ตัดสินด้วยระยะทาง"),
        ("400-meter hurdle race", "วิ่งข้ามรั้ว 400 เมตร", 0, "A running race, judged by time.", "แข่งวิ่ง ตัดสินด้วยเวลา"),
    ]),
    "quiz": [
        Q("Track events are judged by…", "ประเภทลู่ตัดสินด้วย…", [("time", "เวลา"), ("distance", "ระยะทาง"), ("height of the runner", "ความสูงของนักวิ่ง"), ("the color of shoes", "สีรองเท้า")],
          "Track events are judged by time.", "ประเภทลู่ตัดสินด้วยเวลา"),
        Q("Field events are judged by…", "ประเภทลานตัดสินด้วย…", [("distance", "ระยะทาง"), ("time", "เวลา"), ("music", "เพลง"), ("points from fans", "คะแนนจากผู้ชม")],
          "Field events are judged by distance.", "ประเภทลานตัดสินด้วยระยะทาง"),
        Q("In a 4 × 100 meter relay, how far does each runner run?", "ในการวิ่งผลัด 4 × 100 เมตร นักวิ่งแต่ละคนวิ่งกี่เมตร", [("100 meters", "100 เมตร"), ("400 meters", "400 เมตร"), ("4 meters", "4 เมตร"), ("40 meters", "40 เมตร")],
          "Each of the 4 runners runs 100 meters.", "นักวิ่ง 4 คน วิ่งคนละ 100 เมตร"),
        Q("Who usually runs last in a relay team?", "ใครมักวิ่งเป็นคนสุดท้ายในทีมวิ่งผลัด", [("the fastest runner", "คนที่วิ่งเร็วที่สุด"), ("the slowest runner", "คนที่วิ่งช้าที่สุด"), ("the shortest runner", "คนที่ตัวเตี้ยที่สุด"), ("the coach", "โค้ช")],
          "The fastest runner usually runs last.", "คนที่วิ่งเร็วที่สุดมักวิ่งคนสุดท้าย"),
        Q("What happens if you block another runner?", "ถ้ากีดขวางนักวิ่งคนอื่นจะเกิดอะไรขึ้น", [("your team is disqualified", "ทีมถูกตัดสิทธิ์"), ("you get a bonus", "ได้คะแนนพิเศษ"), ("nothing", "ไม่มีอะไร"), ("you run again alone", "ได้วิ่งใหม่คนเดียว")],
          "Your team is disqualified.", "ทีมจะถูกตัดสิทธิ์"),
        Q("In the long jump, you step past the board. This is…", "ในการกระโดดไกล เหยียบเลยกระดาน ถือว่า…", [("a foul", "ฟาวล์"), ("a great jump", "การกระโดดที่ดีมาก"), ("a bonus point", "คะแนนพิเศษ"), ("a relay", "การวิ่งผลัด")],
          "It is a foul, so the jump is not recorded.", "ถือว่าฟาวล์ ไม่นับระยะ"),
        Q("How should you land in the long jump?", "ในการกระโดดไกลควรลงสู่พื้นอย่างไร", [("on both feet, then bend your knees and lean forward", "ลงด้วยเท้าทั้งสอง งอเข่าและโน้มตัวไปข้างหน้า"), ("on your head", "ลงด้วยศีรษะ"), ("on one hand", "ลงด้วยมือข้างเดียว"), ("falling backward", "ล้มไปข้างหลัง")],
          "Land on both feet, then bend your knees and lean forward.", "ลงด้วยเท้าทั้งสอง งอเข่าและโน้มตัวไปข้างหน้า"),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 114, ("From the pictures, which sport should be played at this place?", "จากภาพ กีฬาใดควรเล่นที่สถานที่นี้"), kind="class", classNote=TALK),
        X(("Activity 1", "กิจกรรมที่ 1"), 121, ("Pair up to do a relay race and a long jump, then score each other (baton holding, baton passing, running, jumping, flight, landing, safety).", "จับคู่วิ่งผลัดและกระโดดไกล แล้วให้คะแนนกัน (การจับไม้ การส่งไม้ การวิ่ง การกระโดด การลอยตัว การลงสู่พื้น ความปลอดภัย)"), kind="class", classNote=PE),
        X(("Activity 2", "กิจกรรมที่ 2"), 122, ("Explain how to do the jump in the long jump.", "อธิบายวิธีกระโดดในการกระโดดไกล"),
          answer=("At the board, at top speed, put your body weight on your ankle and push your body up with the power from your ankle. At the same time, swing both arms forward to launch your whole body into the air.", "เมื่อถึงกระดานด้วยความเร็วสูงสุด ทิ้งน้ำหนักตัวลงที่ข้อเท้าแล้วส่งตัวขึ้นด้วยแรงจากข้อเท้า พร้อมเหวี่ยงแขนทั้งสองไปข้างหน้าเพื่อพาตัวลอยขึ้นกลางอากาศ"), key=True),
        X(("Activity 3", "กิจกรรมที่ 3"), 122, ("Make a mind map: how to run a relay race properly and safely.", "เขียนแผนผังความคิด: วิธีวิ่งผลัดอย่างถูกต้องและปลอดภัย"), kind="open",
          answer=("Examples: try not to drop the baton, stay in your lane, never block another runner, pass inside the exchange zone, warm up first.", "ตัวอย่าง: ระวังไม่ทำไม้ผลัดหล่น อยู่ในลู่ของตน ไม่กีดขวางนักวิ่งคนอื่น ส่งไม้ในเขตส่งไม้ อบอุ่นร่างกายก่อน"), key=True),
    ],
}

# ------------------------------------------------------------------ CHAPTER 14
ch14 = {
    "id": "ch14", "title": "Chapter 14: Volleyball", "short": "Volleyball", "pages": "Book p.123 to 132",
    "learn": [
        L("Learn", "Getting to know the ball", "ทำความคุ้นเคยกับลูกบอล", page="📖 p.124", lines=[
            ("Volleyball is a team sport. It builds teamwork and makes you quick, careful, focused and confident.", "วอลเลย์บอลเป็นกีฬาประเภททีม ช่วยให้ทำงานเป็นทีม และทำให้ว่องไว รอบคอบ มีสมาธิ และมั่นใจ"),
            ("Learn the ball's weight, size, shape and how it moves.", "เรียนรู้น้ำหนัก ขนาด รูปร่าง และทิศทางการเคลื่อนที่ของลูก"),
            ("Practise: swing the ball up and down while sitting, switch it between your hands, pass it overhead.", "ฝึก: นั่งแกว่งลูกขึ้นลง ส่งลูกสลับมือ ส่งลูกเหนือศีรษะ"),
        ]),
        L("Learn", "Ready position and underhand pass", "ท่าเตรียมและการเล่นลูกมือล่าง", page="📖 p.125 to 126", lines=[
            ("🧍 <b>Ready position</b>: feet shoulder-width apart, heels a little off the ground, arms at chest level, eyes on the ball.", "🧍 ท่าเตรียม: ยืนเท้ากว้างเท่าช่วงไหล่ ยกส้นเท้าเล็กน้อย ยกแขนระดับอก ตามองลูก"),
            ("🤲 <b>Underhand pass</b>: hit the ball with the middle of your forearms, between wrists and elbows. Hands: cup, fist or interlock position.", "🤲 การเล่นลูกมือล่าง: ให้ลูกกระทบกลางแขนท่อนล่างระหว่างข้อมือกับศอก จับมือแบบถ้วย กำปั้น หรือประสานนิ้ว"),
            ("A slow ball needs more force; a fast ball needs less force.", "ลูกที่มาช้าใช้แรงมาก ลูกที่มาเร็วใช้แรงน้อย"),
        ]),
        L("Learn", "Serve", "การเสิร์ฟ", page="📖 p.126 to 127", lines=[
            ("The <b>serve</b> sends the ball over the net into the other court.", "การเสิร์ฟคือการส่งลูกข้ามตาข่ายไปยังแดนฝ่ายตรงข้าม"),
            ("⬇️ <b>Underhand serve</b>: hold the ball at stomach level, swing your serving hand back, then forward to hit <b>under</b> the ball.", "⬇️ เสิร์ฟมือล่าง: ถือลูกระดับท้อง เหวี่ยงมือที่เสิร์ฟไปข้างหลัง แล้วเหวี่ยงมาตีใต้ลูก"),
            ("⬆️ <b>Overhand serve</b>: toss the ball above your shoulder and hit the back of it with the heel of your palm, stepping forward.", "⬆️ เสิร์ฟมือบน: โยนลูกขึ้นเหนือไหล่ แล้วใช้สันมือตีด้านหลังของลูก พร้อมก้าวเท้าไปข้างหน้า"),
        ]),
        L("Learn", "Set, spike and block", "การเซต การตบ และการสกัดกั้น", page="📖 p.127 to 128", lines=[
            ("🙌 <b>Set</b>: hands above your forehead, fingers spread. Touch the ball with your <b>fingers only</b> and push it up for a teammate.", "🙌 การเซต: มืออยู่เหนือหน้าผาก กางนิ้ว ใช้นิ้วเท่านั้นสัมผัสลูก แล้วดันลูกขึ้นให้เพื่อน"),
            ("💥 <b>Spike</b>: run to the net, jump without touching the net, and hit the ball hard.", "💥 การตบ: วิ่งเข้าหาตาข่าย กระโดดโดยไม่แตะตาข่าย แล้วตีลูกอย่างแรง"),
            ("🧱 <b>Block</b>: get close to the net, jump high and push the ball down into the other side. Land on your toes with bent knees.", "🧱 การสกัดกั้น: เข้าใกล้ตาข่าย กระโดดสูง ดันลูกลงในแดนฝ่ายตรงข้าม ลงด้วยปลายเท้าและงอเข่า"),
        ]),
        L("Rules", "Volleyball rules", "กติกาวอลเลย์บอล", page="📖 p.129 to 131", lines=[
            ("👥 6 players on each team: 3 at the front, 3 at the back.", "👥 แต่ละทีมมีผู้เล่น 6 คน หน้า 3 คน หลัง 3 คน"),
            ("🥅 Net height: 2.43 m for men, 2.24 m for women.", "🥅 ความสูงตาข่าย: ชาย 2.43 เมตร หญิง 2.24 เมตร"),
            ("🔄 When your team wins the serve back, rotate <b>clockwise</b> one position.", "🔄 เมื่อได้สิทธิ์เสิร์ฟคืน ให้หมุนตำแหน่งตามเข็มนาฬิกา 1 ตำแหน่ง"),
            ("🏆 A set is won at 25 points with a 2-point lead. The first team to win 3 sets wins the match. The 5th set goes to 15.", "🏆 ชนะเซตเมื่อได้ 25 คะแนนและนำ 2 คะแนน ทีมที่ชนะ 3 เซตก่อนชนะการแข่งขัน เซตที่ 5 แข่งถึง 15 คะแนน"),
            ("⏱️ Each team can have 2 time-outs of 30 seconds in each set.", "⏱️ แต่ละทีมขอเวลานอกได้ 2 ครั้ง ครั้งละ 30 วินาที ในแต่ละเซต"),
        ]),
    ],
    "words": [
        W("serve", "เสิร์ฟ", "To hit the ball over the net to start play.", "ตีลูกข้ามตาข่ายเพื่อเริ่มเล่น", "It is your turn to serve.", "ถึงตาเธอเสิร์ฟ", pos="verb", emoji="🏐"),
        W("set", "เซต", "To push the ball up with your fingers for a teammate to hit.", "ใช้นิ้วดันลูกขึ้นให้เพื่อนตี", "Set the ball high.", "เซตลูกให้สูง", pos="verb", emoji="🙌"),
        W("spike", "ตบ", "To jump and hit the ball down hard.", "กระโดดและตีลูกลงอย่างแรง", "He spiked the ball over the net.", "เขาตบลูกข้ามตาข่าย", pos="verb", emoji="💥"),
        W("block", "สกัดกั้น", "To stop the other team's ball at the net with your hands.", "ใช้มือกันลูกของฝ่ายตรงข้ามที่ตาข่าย", "Jump high to block.", "กระโดดสูงเพื่อสกัดกั้น", pos="verb", emoji="🧱"),
        W("forearm", "แขนท่อนล่าง", "The part of your arm between the wrist and the elbow.", "ส่วนของแขนระหว่างข้อมือกับศอก", "Pass the ball with your forearms.", "เล่นลูกด้วยแขนท่อนล่าง", emoji="💪"),
        W("rotate", "หมุนตำแหน่ง", "To move to the next position in turn.", "ย้ายไปตำแหน่งถัดไปตามลำดับ", "Rotate clockwise before you serve.", "หมุนตำแหน่งตามเข็มนาฬิกาก่อนเสิร์ฟ", pos="verb", emoji="🔄"),
    ],
    "match": [
        M("underhand pass", "การเล่นลูกมือล่าง", "middle of the forearms", "กลางแขนท่อนล่าง"),
        M("set", "การเซต", "fingers only", "ใช้นิ้วเท่านั้น"),
        M("spike", "การตบ", "jump and hit hard", "กระโดดตีลูกแรง"),
        M("block", "การสกัดกั้น", "stop the ball at the net", "กันลูกที่ตาข่าย"),
        M("players on court", "ผู้เล่นในสนาม", "6 per team", "ทีมละ 6 คน"),
        M("win a set", "ชนะเซต", "25 points, 2-point lead", "25 คะแนน นำ 2 คะแนน"),
    ],
    "quiz": [
        Q("How many players does a volleyball team have on the court?", "ทีมวอลเลย์บอลมีผู้เล่นในสนามกี่คน", [("6", "6"), ("11", "11"), ("5", "5"), ("9", "9")],
          "Each team has 6 players: three at the front and three at the back.", "แต่ละทีมมีผู้เล่น 6 คน หน้าสามคน หลังสามคน"),
        Q("For an underhand pass, the ball should hit…", "ในการเล่นลูกมือล่าง ลูกควรกระทบ…", [("the middle of your forearms", "กลางแขนท่อนล่าง"), ("your palms", "ฝ่ามือ"), ("your elbows", "ศอก"), ("your head", "ศีรษะ")],
          "Hit the ball with the middle of your forearms.", "ให้ลูกกระทบกลางแขนท่อนล่าง"),
        Q("When you set the ball, you touch it with…", "เมื่อเซตลูก ใช้…สัมผัสลูก", [("your fingers only", "นิ้วเท่านั้น"), ("your palms", "ฝ่ามือ"), ("your fists", "กำปั้น"), ("your feet", "เท้า")],
          "Touch the ball with your fingers only, never the flat of the hand.", "ใช้นิ้วเท่านั้นสัมผัสลูก ไม่ใช้ฝ่ามือ"),
        Q("When your team wins the serve back, you rotate…", "เมื่อได้สิทธิ์เสิร์ฟคืน ผู้เล่นหมุนตำแหน่ง…", [("clockwise", "ตามเข็มนาฬิกา"), ("counter-clockwise", "ทวนเข็มนาฬิกา"), ("two positions", "2 ตำแหน่ง"), ("not at all", "ไม่หมุน")],
          "Rotate clockwise one position.", "หมุนตามเข็มนาฬิกา 1 ตำแหน่ง"),
        Q("A set is won at…", "ชนะเซตเมื่อได้…", [("25 points with a 2-point lead", "25 คะแนนและนำ 2 คะแนน"), ("10 points", "10 คะแนน"), ("50 points", "50 คะแนน"), ("1 point", "1 คะแนน")],
          "A set is won at 25 points with a 2-point lead.", "ชนะเซตเมื่อได้ 25 คะแนนและนำ 2 คะแนน"),
        Q("Which skill stops the ball at the net?", "ทักษะใดใช้กันลูกที่ตาข่าย", [("block", "การสกัดกั้น"), ("serve", "การเสิร์ฟ"), ("set", "การเซต"), ("ready position", "ท่าเตรียม")],
          "The block stops the ball at the net.", "การสกัดกั้นใช้กันลูกที่ตาข่าย"),
        Q("If the ball comes slowly, you should pass it with…", "ถ้าลูกมาช้า ควรเล่นลูกด้วย…", [("more force", "แรงมากขึ้น"), ("less force", "แรงน้อยลง"), ("no force", "ไม่ใช้แรง"), ("your head", "ศีรษะ")],
          "A slow ball needs more force.", "ลูกที่มาช้าต้องใช้แรงมากขึ้น"),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 123, ("What skill is she using to play volleyball?", "เธอใช้ทักษะใดในการเล่นวอลเลย์บอล"), kind="class", classNote=TALK),
        X(("Activity 1", "กิจกรรมที่ 1"), 132, ("In groups of 6 to 8, practise the volleyball skills (ready position, underhand pass, serves, set, spike, block) and score each other.", "แบ่งกลุ่ม 6 ถึง 8 คน ฝึกทักษะวอลเลย์บอล (ท่าเตรียม เล่นลูกมือล่าง เสิร์ฟ เซต ตบ สกัดกั้น) แล้วให้คะแนนกัน"), kind="class", classNote=PE),
        X(("Activity 2: Getting used to the ball", "กิจกรรมที่ 2: ความคุ้นเคยกับลูก"), 132, ("How do you practise getting used to the ball?", "ฝึกความคุ้นเคยกับลูกอย่างไร"),
          answer=("Learn its weight, size, shape and how it moves. Practise switching the ball between both hands.", "เรียนรู้น้ำหนัก ขนาด รูปร่าง และทิศทางการเคลื่อนที่ของลูก ฝึกส่งลูกสลับระหว่างมือทั้งสอง"), key=True),
        X(("Activity 2: Serve", "กิจกรรมที่ 2: การเสิร์ฟ"), 132, ("How do you practise the serve?", "ฝึกการเสิร์ฟอย่างไร"),
          answer=("Swing your serving hand back as you toss the ball in the air. As the ball drops, swing your serving hand forward to hit it.", "เหวี่ยงมือที่เสิร์ฟไปข้างหลังขณะโยนลูกขึ้น เมื่อลูกตกลงมา เหวี่ยงมือไปข้างหน้าเพื่อตีลูก"), key=True),
        X(("Activity 2: Set", "กิจกรรมที่ 2: การเซต"), 132, ("How do you practise the set?", "ฝึกการเซตอย่างไร"),
          answer=("Put both hands above your forehead with fingers spread. Touch the ball with your fingers and straighten your knees and arms to push it where you want.", "วางมือทั้งสองเหนือหน้าผาก กางนิ้ว ใช้นิ้วสัมผัสลูก แล้วเหยียดเข่าและแขนดันลูกไปทิศทางที่ต้องการ"), key=True),
        X(("Activity 2: Hit", "กิจกรรมที่ 2: การตบ"), 132, ("How do you practise the hit (spike)?", "ฝึกการตบอย่างไร"),
          answer=("Bend your knees or run to the net and jump as high as you can. At the same time, pull your hitting hand back, then hit the ball where you want.", "ย่อเข่าหรือวิ่งเข้าหาตาข่ายแล้วกระโดดให้สูงที่สุด พร้อมง้างมือไปข้างหลัง แล้วตีลูกไปทิศทางที่ต้องการ"), key=True),
        X(("Activity 2: Block", "กิจกรรมที่ 2: การสกัดกั้น"), 132, ("How do you practise the block?", "ฝึกการสกัดกั้นอย่างไร"),
          answer=("Lower your body and jump as high as you can. At the same time, raise both hands to block the ball and push it down.", "ย่อตัวแล้วกระโดดให้สูงที่สุด พร้อมยกมือทั้งสองขึ้นกันลูกแล้วดันลูกลง"), key=True),
    ],
}

# ------------------------------------------------------------------ CHAPTER 15
ch15 = {
    "id": "ch15", "title": "Chapter 15: Sepak Takraw", "short": "Sepak Takraw", "pages": "Book p.133 to 139",
    "learn": [
        L("Learn", "What is takraw?", "ตะกร้อคืออะไร", page="📖 p.133 to 134", lines=[
            ("<b>Sepak takraw</b> (takraw) is a traditional Thai sport played with a woven ball. We keep it alive as part of Thai culture.", "เซปักตะกร้อ (ตะกร้อ) เป็นกีฬาพื้นบ้านของไทย เล่นด้วยลูกที่สานขึ้น เราช่วยกันอนุรักษ์ไว้เป็นวัฒนธรรมไทย"),
            ("Boys and girls of any age can play, and the ball is easy to find.", "เล่นได้ทั้งชายและหญิงทุกวัย และหาอุปกรณ์ได้ง่าย"),
            ("It builds agility, decision-making and team spirit, and it is a good way to use free time.", "ช่วยพัฒนาความคล่องแคล่ว การตัดสินใจ และความสามัคคี และเป็นการใช้เวลาว่างให้เกิดประโยชน์"),
        ]),
        L("Learn", "5 takraw skills", "ทักษะตะกร้อ 5 ทักษะ", page="📖 p.134 to 135", lines=[
            ("1) <b>Inside kick</b>: swing your leg in and up like a pendulum; hit with the flat inside of your foot.", "1) เดาะลูกด้วยข้างเท้าด้านใน: เหวี่ยงขาเข้าและขึ้นเหมือนลูกตุ้ม ใช้ข้างเท้าด้านในสัมผัสลูก"),
            ("2) <b>Outside kick</b>: swing your leg out and up; hit with the flat outside of your foot.", "2) เดาะลูกด้วยข้างเท้าด้านนอก: เหวี่ยงขาออกและขึ้น ใช้ข้างเท้าด้านนอกสัมผัสลูก"),
            ("3) <b>Front foot kick (toe kick)</b>: point your toes down and flick the ball up with the top of your toes.", "3) เดาะลูกด้วยหลังเท้า (ปลายเท้า): งุ้มปลายเท้าลงแล้วสะบัดลูกขึ้นด้วยหลังปลายเท้า"),
            ("4) <b>Playing with knee</b>: lift your knee quickly and bounce the ball about a hand's length.", "4) เดาะลูกด้วยเข่า: ยกเข่าขึ้นเร็ว ๆ ให้ลูกกระดอนสูงประมาณหนึ่งฝ่ามือ"),
            ("5) <b>Playing with head</b>: bend your knees a little, spring up and hit the ball with your upper forehead.", "5) เล่นลูกด้วยศีรษะ: ย่อเข่าเล็กน้อย ดีดตัวขึ้นแล้วใช้หน้าผากส่วนบนกระทบลูก"),
        ]),
        L("Rules", "Takraw Wong (circle takraw)", "ตะกร้อวง", page="📖 p.136 to 138", lines=[
            ("The field is two circles, a small one inside a large one, each split into 6 parts.", "สนามเป็นวงกลม 2 วง วงเล็กอยู่ในวงใหญ่ แต่ละวงแบ่งเป็น 6 ส่วน"),
            ("A team has 6 players in 3 pairs. Each pair plays in turn for up to 10 minutes.", "ทีมหนึ่งมี 6 คน แบ่งเป็น 3 คู่ แต่ละคู่ผลัดกันเล่นไม่เกิน 10 นาที"),
            ("Only balls played with the <b>front foot</b> score points.", "นับคะแนนเฉพาะลูกที่เล่นด้วยหลังเท้าเท่านั้น"),
            ("❌ <b>Dead ball</b>: the ball hits the floor, a player touches it with a hand, or holds it more than once.", "❌ ลูกตาย: ลูกตกพื้น ผู้เล่นใช้มือแตะลูก หรือเลี้ยงลูกเกินหนึ่งครั้ง"),
            ("🏆 The team with the most points wins.", "🏆 ทีมที่ได้คะแนนมากที่สุดชนะ"),
        ]),
    ],
    "words": [
        W("takraw", "ตะกร้อ", "A Thai sport where you keep a woven ball in the air with your feet, knees and head.", "กีฬาไทยที่ใช้เท้า เข่า และศีรษะเล่นลูกที่สานขึ้นไม่ให้ตกพื้น", "Let's play takraw after school.", "ไปเล่นตะกร้อหลังเลิกเรียนกัน", emoji="🟤"),
        W("pendulum", "ลูกตุ้ม", "Something that swings back and forth.", "สิ่งที่แกว่งไปมา", "Swing your leg like a pendulum.", "เหวี่ยงขาเหมือนลูกตุ้ม", emoji="🕰️"),
        W("kick", "เตะ เดาะ", "To hit something with your foot.", "ใช้เท้ากระทบสิ่งของ", "Kick the ball up with the inside of your foot.", "เดาะลูกขึ้นด้วยข้างเท้าด้านใน", pos="verb", emoji="🦶"),
        W("dead ball", "ลูกตาย", "When the ball is out of play, for example it hits the floor.", "เมื่อลูกหยุดเล่น เช่น ตกพื้น", "If the ball hits the floor, it is a dead ball.", "ถ้าลูกตกพื้น ถือเป็นลูกตาย", emoji="❌"),
        W("pair", "คู่", "Two people together.", "คนสองคนที่อยู่ด้วยกัน", "Each team has 3 pairs.", "แต่ละทีมมี 3 คู่", emoji="👫"),
    ],
    "match": [
        M("inside kick", "เดาะข้างเท้าด้านใน", "flat inside of the foot", "ข้างเท้าด้านใน"),
        M("outside kick", "เดาะข้างเท้าด้านนอก", "flat outside of the foot", "ข้างเท้าด้านนอก"),
        M("toe kick", "เดาะหลังเท้า", "top of the toes", "หลังปลายเท้า"),
        M("playing with head", "เล่นลูกด้วยศีรษะ", "upper forehead", "หน้าผากส่วนบน"),
        M("dead ball", "ลูกตาย", "the ball hits the floor", "ลูกตกพื้น"),
    ],
    "quiz": [
        Q("Sepak takraw is a…", "เซปักตะกร้อเป็น…", [("traditional Thai sport", "กีฬาพื้นบ้านของไทย"), ("Japanese dance", "การเต้นของญี่ปุ่น"), ("swimming race", "การแข่งว่ายน้ำ"), ("board game", "เกมกระดาน")],
          "Sepak takraw is a traditional Thai sport.", "เซปักตะกร้อเป็นกีฬาพื้นบ้านของไทย"),
        Q("For the inside kick, you hit the ball with…", "ในการเดาะข้างเท้าด้านใน ใช้…สัมผัสลูก", [("the flat inside of your foot", "ข้างเท้าด้านใน"), ("your hand", "มือ"), ("your heel", "ส้นเท้า"), ("your elbow", "ศอก")],
          "Use the flat inside of your foot.", "ใช้ข้างเท้าด้านใน"),
        Q("When playing with your head, you hit the ball with…", "เมื่อเล่นลูกด้วยศีรษะ ใช้…กระทบลูก", [("your upper forehead", "หน้าผากส่วนบน"), ("your nose", "จมูก"), ("the back of your head", "ท้ายทอย"), ("your chin", "คาง")],
          "Hit it with your upper forehead.", "ใช้หน้าผากส่วนบนกระทบลูก"),
        Q("In Takraw Wong, how many players are in a team?", "ในตะกร้อวง ทีมหนึ่งมีผู้เล่นกี่คน", [("6", "6"), ("2", "2"), ("11", "11"), ("4", "4")],
          "A team has 6 players in 3 pairs.", "ทีมหนึ่งมี 6 คน แบ่งเป็น 3 คู่"),
        Q("Which is a dead ball?", "ข้อใดเป็นลูกตาย", [("touching the ball with your hand", "ใช้มือแตะลูก"), ("an inside kick", "เดาะข้างเท้าด้านใน"), ("a front foot kick", "เดาะหลังเท้า"), ("a knee bounce", "เดาะด้วยเข่า")],
          "Touching the ball with your hand is a dead ball.", "การใช้มือแตะลูกถือเป็นลูกตาย"),
        Q("In Takraw Wong, which balls score points?", "ในตะกร้อวง ลูกแบบใดนับคะแนน", [("balls played with the front foot", "ลูกที่เล่นด้วยหลังเท้า"), ("balls played with the head", "ลูกที่เล่นด้วยศีรษะ"), ("balls that hit the floor", "ลูกที่ตกพื้น"), ("balls thrown by hand", "ลูกที่โยนด้วยมือ")],
          "Only balls played with the front foot score.", "นับคะแนนเฉพาะลูกที่เล่นด้วยหลังเท้า"),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 133, ("What do you call the sport in the picture? Have you watched it? Where?", "กีฬาในภาพเรียกว่าอะไร เคยดูไหม ดูที่ไหน"), kind="class", classNote=TALK),
        X(("Activity 1", "กิจกรรมที่ 1"), 139, ("Pair up to practise takraw (inside kick, outside kick, front foot kick, knee, head) and score each other.", "จับคู่ฝึกตะกร้อ (ข้างเท้าด้านใน ข้างเท้าด้านนอก หลังเท้า เข่า ศีรษะ) แล้วให้คะแนนกัน"), kind="class", classNote=PE),
    ] + [
        X((f"Activity 2: Picture {n}", f"กิจกรรมที่ 2: ภาพที่ {n}"), 139, (q, qt), choices=["Inside kick", "Outside kick", "Front foot kick", "Playing with knee"], right=r,
          answer=(a, at), why=(why, wt), key=True)
        for n, q, qt, r, a, at, why, wt in [
            (1, "Picture 1: a player swings the leg in and up and hits the ball with the inside of the foot. What is this skill?", "ภาพที่ 1: ผู้เล่นเหวี่ยงขาเข้าและขึ้น ใช้ข้างเท้าด้านในสัมผัสลูก ทักษะนี้คืออะไร", 0, "Inside kick", "เดาะลูกด้วยข้างเท้าด้านใน",
             "Lift up the leg and swing the foot and lower leg in and up sideways.", "ยกขาขึ้น แล้วเหวี่ยงเท้าและขาท่อนล่างเข้าและขึ้นทางด้านข้าง"),
            (2, "Picture 2: a player bounces the ball up with a raised knee. What is this skill?", "ภาพที่ 2: ผู้เล่นเดาะลูกขึ้นด้วยเข่าที่ยกขึ้น ทักษะนี้คืออะไร", 3, "Playing with knee", "เดาะลูกด้วยเข่า",
             "Raise the knee of the other leg in the air.", "ยกเข่าของอีกขาขึ้นกลางอากาศ"),
            (3, "Picture 3: a player flicks the ball up with the top of the toes. What is this skill?", "ภาพที่ 3: ผู้เล่นสะบัดลูกขึ้นด้วยหลังปลายเท้า ทักษะนี้คืออะไร", 2, "Front foot kick (toe kick)", "เดาะลูกด้วยหลังเท้า (ปลายเท้า)",
             "Bend the toes downward and touch the ball with the top of the toes.", "งุ้มปลายเท้าลงและใช้หลังปลายเท้าสัมผัสลูก"),
            (4, "Picture 4: a player swings the leg outward and hits the ball with the outside of the foot. What is this skill?", "ภาพที่ 4: ผู้เล่นเหวี่ยงขาออกด้านนอก ใช้ข้างเท้าด้านนอกสัมผัสลูก ทักษะนี้คืออะไร", 1, "Outside kick", "เดาะลูกด้วยข้างเท้าด้านนอก",
             "Lift up the leg and kick the ball up with the flat, outside surface of the foot.", "ยกขาขึ้นแล้วเดาะลูกขึ้นด้วยข้างเท้าด้านนอก"),
        ]
    ],
}

# ------------------------------------------------------------------ CHAPTER 16
ch16 = {
    "id": "ch16", "title": "Chapter 16: Physical Fitness", "short": "Fitness", "pages": "Book p.140 to 147",
    "learn": [
        L("Learn", "What is physical fitness?", "สมรรถภาพทางกายคืออะไร", page="📖 p.141", lines=[
            ("<b>Physical fitness</b> means your body can do activities well without getting too tired, with energy left for other things.", "สมรรถภาพทางกาย คือความสามารถของร่างกายในการทำกิจกรรมได้ดีโดยไม่เหนื่อยเกินไป และยังมีแรงเหลือทำสิ่งอื่น"),
            ("A <b>fitness test</b> shows how strong your body is, so you can fix weak points.", "การทดสอบสมรรถภาพบอกว่าร่างกายแข็งแรงแค่ไหน เพื่อปรับปรุงจุดที่ยังอ่อน"),
            ("Steps: health check-up, measure weight, height and age, do the tests, compare with the standards, keep records, improve weak points.", "ขั้นตอน: ตรวจสุขภาพ วัดน้ำหนัก ส่วนสูง และอายุ ทำแบบทดสอบ เทียบกับเกณฑ์ บันทึกผล และพัฒนาจุดอ่อน"),
        ]),
        L("Learn", "6 fitness tests", "แบบทดสอบสมรรถภาพ 6 รายการ", page="📖 p.141 to 143", table=[
            ["Test<br>แบบทดสอบ", "What it tests<br>ทดสอบอะไร"],
            ["50-meter sprint<br>วิ่งเร็ว 50 เมตร", "speed (seconds)<br>ความเร็ว (วินาที)"],
            ["Long jump<br>ยืนกระโดดไกล", "leg muscle power (cm)<br>พลังกล้ามเนื้อขา (เซนติเมตร)"],
            ["30-second sit-ups<br>ลุกนั่ง 30 วินาที", "muscle endurance (times)<br>ความอดทนของกล้ามเนื้อ (ครั้ง)"],
            ["Picking up objects<br>วิ่งเก็บของ", "agility (seconds)<br>ความคล่องแคล่ว (วินาที)"],
            ["Bending forward<br>นั่งงอตัวไปข้างหน้า", "flexibility (cm)<br>ความอ่อนตัว (เซนติเมตร)"],
            ["Grip strength<br>แรงบีบมือ", "muscle strength (kg)<br>ความแข็งแรงของกล้ามเนื้อ (กิโลกรัม)"],
        ], note=("Do each test twice and record your best result.", "ทดสอบแต่ละรายการสองครั้ง แล้วบันทึกผลที่ดีที่สุด")),
        L("Learn", "How to do some tests", "วิธีทดสอบบางรายการ", page="📖 p.142 to 143", lines=[
            ("🧎 <b>Sit-ups</b>: lie on your back, knees bent, hands by your ears, a partner holds your ankles. Sit up and put your head between your knees. Count for 30 seconds.", "🧎 ลุกนั่ง: นอนหงาย งอเข่า มือไว้ข้างหู เพื่อนจับข้อเท้า ลุกขึ้นให้ศีรษะอยู่ระหว่างเข่า นับจำนวนครั้งใน 30 วินาที"),
            ("🪵 <b>Picking up objects</b>: run to the circle, pick up a stick, run back and put it down gently (never throw it). Do it again with the second stick.", "🪵 วิ่งเก็บของ: วิ่งไปที่วงกลม หยิบไม้ วิ่งกลับมาวางเบา ๆ (ห้ามโยน) แล้วทำอีกครั้งกับไม้อันที่สอง"),
            ("🤏 <b>Grip strength</b>: put chalk on your hands, then squeeze the gripper as hard as you can without swinging it.", "🤏 แรงบีบมือ: ทาผงชอล์กที่มือ แล้วบีบเครื่องวัดให้แรงที่สุดโดยไม่เหวี่ยง"),
        ], note=("A score below 3 on the standards table means that part of your fitness needs work.", "ถ้าได้คะแนนต่ำกว่า 3 ตามเกณฑ์ แสดงว่าสมรรถภาพด้านนั้นต้องปรับปรุง")),
        L("Learn", "Getting fitter", "การพัฒนาสมรรถภาพ", page="📖 p.145 to 146", lines=[
            ("Low scores? Don't worry! Regular exercise makes you fitter.", "คะแนนต่ำไม่ต้องกังวล การออกกำลังกายสม่ำเสมอช่วยให้สมรรถภาพดีขึ้น"),
            ("⚖️ <b>Balance</b>: stand on one leg with the other leg pointing forward.", "⚖️ การทรงตัว: ยืนขาเดียว เหยียดอีกขาไปข้างหน้า"),
            ("🧘 <b>Flexibility</b>: sit with legs straight and reach for your toes.", "🧘 ความอ่อนตัว: นั่งเหยียดขาตรงแล้วก้มแตะปลายเท้า"),
            ("💪 <b>Strength</b>: push-ups, jumping to touch a target.", "💪 ความแข็งแรง: วิดพื้น กระโดดแตะเป้า"),
            ("⚡ <b>Speed</b>: run back and forth between two poles 20 meters apart, or run 100 meters.", "⚡ ความเร็ว: วิ่งกลับไปกลับมาระหว่างเสา 2 ต้นที่ห่างกัน 20 เมตร หรือวิ่ง 100 เมตร"),
            ("Test again later and record your progress.", "ทดสอบอีกครั้งภายหลังและบันทึกความก้าวหน้า"),
        ]),
    ],
    "words": [
        W("physical fitness", "สมรรถภาพทางกาย", "How well your body can do activities without getting too tired.", "ความสามารถของร่างกายในการทำกิจกรรมโดยไม่เหนื่อยเกินไป", "Exercise improves physical fitness.", "การออกกำลังกายช่วยพัฒนาสมรรถภาพทางกาย", emoji="💪"),
        W("speed", "ความเร็ว", "How fast you move.", "การเคลื่อนที่ได้เร็วแค่ไหน", "The 50-meter sprint tests speed.", "วิ่งเร็ว 50 เมตรทดสอบความเร็ว", emoji="⚡"),
        W("agility", "ความคล่องแคล่ว", "Being able to move and change direction quickly.", "ความสามารถในการเคลื่อนที่และเปลี่ยนทิศทางได้รวดเร็ว", "Picking up objects tests agility.", "วิ่งเก็บของทดสอบความคล่องแคล่ว", emoji="🐇"),
        W("sit-up", "ลุกนั่ง", "Lying on your back and sitting up again and again.", "นอนหงายแล้วลุกขึ้นนั่งซ้ำ ๆ", "I did 15 sit-ups in 30 seconds.", "ฉันลุกนั่งได้ 15 ครั้งใน 30 วินาที", emoji="🧎"),
        W("grip", "การบีบ การจับ", "Holding something tightly with your hand.", "การจับสิ่งของด้วยมือให้แน่น", "Squeeze the grip tester hard.", "บีบเครื่องวัดแรงบีบมือให้แรง", emoji="🤏"),
        W("progress", "ความก้าวหน้า", "Getting better over time.", "การพัฒนาดีขึ้นตามเวลา", "Record your progress every term.", "บันทึกความก้าวหน้าทุกภาคเรียน", emoji="📈"),
    ],
    "match": [
        M("50-meter sprint", "วิ่งเร็ว 50 เมตร", "speed", "ความเร็ว"),
        M("long jump test", "ยืนกระโดดไกล", "leg muscle power", "พลังกล้ามเนื้อขา"),
        M("30-second sit-ups", "ลุกนั่ง 30 วินาที", "muscle endurance", "ความอดทนของกล้ามเนื้อ"),
        M("picking up objects", "วิ่งเก็บของ", "agility", "ความคล่องแคล่ว"),
        M("bending forward", "นั่งงอตัวไปข้างหน้า", "flexibility", "ความอ่อนตัว"),
        M("grip strength test", "แรงบีบมือ", "muscle strength", "ความแข็งแรงของกล้ามเนื้อ"),
    ],
    "sort": sort(("Which kind of fitness activity?", "กิจกรรมพัฒนาสมรรถภาพด้านใด"), [("⚖️ Balance", "ทรงตัว"), ("🧘 Flexibility", "อ่อนตัว"), ("💪 Strength", "แข็งแรง"), ("⚡ Speed", "ความเร็ว")], [
        ("Stand on one leg, other leg forward", "ยืนขาเดียว เหยียดอีกขาไปข้างหน้า", 0, "Keeping steady on one leg is balance.", "การยืนขาเดียวให้มั่นคงคือการทรงตัว"),
        ("Sit and reach for your toes", "นั่งแล้วก้มแตะปลายเท้า", 1, "Stretching to your toes builds flexibility.", "การยืดไปแตะปลายเท้าช่วยความอ่อนตัว"),
        ("Push-ups", "วิดพื้น", 2, "Push-ups build muscle strength.", "การวิดพื้นช่วยความแข็งแรงของกล้ามเนื้อ"),
        ("Run 100 meters", "วิ่ง 100 เมตร", 3, "Sprinting builds speed.", "การวิ่งเร็วช่วยความเร็ว"),
        ("Bend backward with hands on hips", "มือท้าวสะเอวแล้วแอ่นตัวไปข้างหลัง", 1, "Bending your body builds flexibility.", "การงอตัวช่วยความอ่อนตัว"),
        ("Jump high to touch a target", "กระโดดสูงแตะเป้า", 2, "Jumping high builds leg strength.", "การกระโดดสูงช่วยความแข็งแรงของขา"),
        ("Roll a ball and try to outrun it", "กลิ้งลูกบอลแล้ววิ่งแซง", 3, "Racing the ball builds speed.", "การวิ่งแข่งกับลูกบอลช่วยความเร็ว"),
        ("Kneel, hands behind your back, then stand up", "คุกเข่า มือไพล่หลัง แล้วลุกขึ้นยืน", 0, "Standing up without your hands needs balance.", "การลุกขึ้นโดยไม่ใช้มือต้องใช้การทรงตัว"),
    ]),
    "quiz": [
        Q("Which test checks your speed?", "แบบทดสอบใดวัดความเร็ว", [("50-meter sprint", "วิ่งเร็ว 50 เมตร"), ("grip strength test", "แรงบีบมือ"), ("bending forward", "นั่งงอตัวไปข้างหน้า"), ("30-second sit-ups", "ลุกนั่ง 30 วินาที")],
          "The 50-meter sprint tests speed.", "วิ่งเร็ว 50 เมตรทดสอบความเร็ว"),
        Q("The 30-second sit-up tests…", "ลุกนั่ง 30 วินาทีทดสอบ…", [("muscle endurance", "ความอดทนของกล้ามเนื้อ"), ("eyesight", "สายตา"), ("speed", "ความเร็ว"), ("hearing", "การได้ยิน")],
          "Sit-ups test muscle endurance.", "การลุกนั่งทดสอบความอดทนของกล้ามเนื้อ"),
        Q("The grip strength test is recorded in…", "ผลการทดสอบแรงบีบมือบันทึกเป็น…", [("kilograms", "กิโลกรัม"), ("seconds", "วินาที"), ("meters", "เมตร"), ("times", "ครั้ง")],
          "Grip strength is recorded in kilograms (kg).", "แรงบีบมือบันทึกเป็นกิโลกรัม"),
        Q("In picking up objects, what must you NOT do with the stick?", "ในการวิ่งเก็บของ ห้ามทำอะไรกับไม้", [("toss it", "โยน"), ("pick it up", "หยิบ"), ("carry it", "ถือ"), ("put it in the circle", "วางในวงกลม")],
          "Do not toss it: put it down gently.", "ห้ามโยน ให้วางเบา ๆ"),
        Q("How many times do you do each test?", "ทดสอบแต่ละรายการกี่ครั้ง", [("twice, and record the best", "สองครั้ง แล้วบันทึกผลที่ดีที่สุด"), ("once only", "ครั้งเดียว"), ("ten times", "สิบครั้ง"), ("never", "ไม่ต้องทดสอบ")],
          "Do it twice, and record the best result.", "ทดสอบสองครั้ง แล้วบันทึกผลที่ดีที่สุด"),
        Q("Your fitness score is low. What should you do?", "คะแนนสมรรถภาพต่ำ ควรทำอย่างไร", [("exercise regularly and test again", "ออกกำลังกายสม่ำเสมอแล้วทดสอบอีกครั้ง"), ("stop all sports", "เลิกเล่นกีฬาทั้งหมด"), ("feel sad and give up", "เสียใจแล้วยอมแพ้"), ("eat more sweets", "กินขนมหวานมากขึ้น")],
          "Exercise regularly and test again to see your progress.", "ออกกำลังกายสม่ำเสมอแล้วทดสอบอีกครั้งเพื่อดูความก้าวหน้า"),
        Q("Bending forward tests…", "การนั่งงอตัวไปข้างหน้าทดสอบ…", [("flexibility", "ความอ่อนตัว"), ("speed", "ความเร็ว"), ("strength", "ความแข็งแรง"), ("agility", "ความคล่องแคล่ว")],
          "Bending forward tests flexibility.", "การนั่งงอตัวไปข้างหน้าทดสอบความอ่อนตัว"),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 140, ("What physical skill is tested in each picture?", "แต่ละภาพทดสอบสมรรถภาพด้านใด"), kind="class", classNote=TALK),
        X(("Activity", "กิจกรรม"), 147, ("Do the 6 fitness tests and write your results in the test form (1st try, 2nd try, best result).", "ทดสอบสมรรถภาพ 6 รายการ แล้วบันทึกผลในแบบบันทึก (ครั้งที่ 1 ครั้งที่ 2 ผลที่ดีที่สุด)"), kind="class",
          classNote=("We do the tests together in the PE lesson with T. Roy.", "เราจะทดสอบด้วยกันในคาบพลศึกษากับครูรอย")),
    ],
}

S13, S14, S15, S16 = ("Athletics · Book p.115 to 120", "Volleyball · Book p.124 to 131", "Sepak Takraw · Book p.134 to 138", "Fitness · Book p.141 to 146")
bank = [
    B("Athletics is also called…", "กรีฑาเรียกอีกอย่างว่า…", [("track and field", "ลู่และลาน"), ("ball games", "เกมลูกบอล"), ("water sports", "กีฬาทางน้ำ"), ("board games", "เกมกระดาน")],
      "Athletics is also called track and field.", "กรีฑาเรียกอีกอย่างว่าลู่และลาน", S13),
    B("Which is a field event?", "ข้อใดเป็นกรีฑาประเภทลาน", [("high jump", "กระโดดสูง"), ("100-meter race", "วิ่ง 100 เมตร"), ("4 × 100 meter relay", "วิ่งผลัด 4 × 100 เมตร"), ("400-meter hurdles", "วิ่งข้ามรั้ว 400 เมตร")],
      "The high jump is a field event.", "กระโดดสูงเป็นประเภทลาน", S13),
    B("How long is the relay exchange zone?", "เขตส่งไม้ยาวประมาณเท่าไร", [("about 20 meters", "ประมาณ 20 เมตร"), ("about 2 meters", "ประมาณ 2 เมตร"), ("about 100 meters", "ประมาณ 100 เมตร"), ("about 1 kilometer", "ประมาณ 1 กิโลเมตร")],
      "The exchange zone is about 20 meters long.", "เขตส่งไม้ยาวประมาณ 20 เมตร", S13),
    B("Running on the bend, you lean…", "เมื่อวิ่งทางโค้ง ควรเอนตัว…", [("toward the inside of the lane", "เข้าหาด้านในของลู่"), ("toward the outside", "ออกด้านนอก"), ("backward", "ไปข้างหลัง"), ("not at all", "ไม่เอนเลย")],
      "Lean toward the inside of the lane.", "เอนตัวเข้าหาด้านในของลู่", S13),
    B("In the long jump run-up, your speed should…", "ในการวิ่งก่อนกระโดดไกล ความเร็วควร…", [("increase little by little to top speed", "เพิ่มขึ้นทีละน้อยจนเร็วที่สุด"), ("stay very slow", "ช้ามากตลอด"), ("stop before the board", "หยุดก่อนถึงกระดาน"), ("go fast then slow", "เร็วแล้วช้าลง")],
      "Increase speed little by little to top speed at the board.", "เพิ่มความเร็วทีละน้อยจนเร็วที่สุดเมื่อถึงกระดาน", S13),
    B("Long jump distance is measured to…", "การวัดระยะกระโดดไกลวัดถึง…", [("the nearest mark your body makes", "รอยที่ใกล้ที่สุดที่ร่างกายทำไว้"), ("the farthest mark", "รอยที่ไกลที่สุด"), ("where your hands land", "จุดที่มือลง"), ("the end of the sandbox", "ปลายบ่อทราย")],
      "It is measured to the nearest mark your body makes in the sand.", "วัดถึงรอยในทรายที่ใกล้ที่สุดที่ร่างกายทำไว้", S13),
    B("The net for men's volleyball is…", "ตาข่ายวอลเลย์บอลชายสูง…", [("2.43 m", "2.43 เมตร"), ("2.24 m", "2.24 เมตร"), ("1.00 m", "1.00 เมตร"), ("3.50 m", "3.50 เมตร")],
      "For men, the net is 2.43 m high.", "สำหรับชาย ตาข่ายสูง 2.43 เมตร", S14),
    B("In the ready position, your feet are…", "ในท่าเตรียม เท้าทั้งสอง…", [("shoulder-width apart", "กว้างเท่าช่วงไหล่"), ("together", "ชิดกัน"), ("crossed", "ไขว้กัน"), ("very wide apart", "กว้างมาก")],
      "Stand with your feet shoulder-width apart.", "ยืนเท้ากว้างเท่าช่วงไหล่", S14),
    B("In the overhand serve, you hit the ball with…", "ในการเสิร์ฟมือบน ใช้…ตีลูก", [("the heel of your palm", "สันมือ"), ("your fingertips", "ปลายนิ้ว"), ("your forearm", "แขนท่อนล่าง"), ("your foot", "เท้า")],
      "Hit the ball with the heel of your palm.", "ใช้สันมือตีลูก", S14),
    B("How many sets must a team win to win the match?", "ต้องชนะกี่เซตจึงชนะการแข่งขัน", [("3", "3"), ("5", "5"), ("1", "1"), ("2", "2")],
      "The first team to win 3 sets wins the match.", "ทีมที่ชนะ 3 เซตก่อนชนะการแข่งขัน", S14),
    B("In the spike, you must not touch…", "ในการตบ ห้ามแตะ…", [("the net", "ตาข่าย"), ("the ball", "ลูกบอล"), ("the floor after landing", "พื้นหลังลงสู่พื้น"), ("your shoes", "รองเท้า")],
      "Jump without touching the net.", "กระโดดโดยไม่แตะตาข่าย", S14),
    B("Each team can call how many time-outs in a set?", "แต่ละทีมขอเวลานอกได้กี่ครั้งในหนึ่งเซต", [("2", "2"), ("10", "10"), ("0", "0"), ("6", "6")],
      "Each team can have 2 time-outs of 30 seconds per set.", "แต่ละทีมขอเวลานอกได้ 2 ครั้ง ครั้งละ 30 วินาที ต่อเซต", S14),
    B("Takraw helps players build…", "ตะกร้อช่วยพัฒนา…", [("agility and team spirit", "ความคล่องแคล่วและความสามัคคี"), ("laziness", "ความขี้เกียจ"), ("bad eyesight", "สายตาไม่ดี"), ("fear", "ความกลัว")],
      "It builds agility and team spirit.", "ช่วยพัฒนาความคล่องแคล่วและความสามัคคี", S15),
    B("For the front foot kick, your toes point…", "ในการเดาะหลังเท้า ปลายเท้า…", [("downward", "งุ้มลง"), ("upward", "ชี้ขึ้น"), ("sideways", "ชี้ไปด้านข้าง"), ("backward", "ชี้ไปข้างหลัง")],
      "Point your toes downward and touch the ball with the top of the toes.", "งุ้มปลายเท้าลงและใช้หลังปลายเท้าสัมผัสลูก", S15),
    B("When playing with your knee, the ball bounces about…", "เมื่อเดาะลูกด้วยเข่า ลูกกระดอนสูงประมาณ…", [("a hand's length", "หนึ่งฝ่ามือ"), ("two meters", "2 เมตร"), ("over your head", "เหนือศีรษะ"), ("not at all", "ไม่กระดอน")],
      "It bounces about a hand's length.", "ลูกกระดอนสูงประมาณหนึ่งฝ่ามือ", S15),
    B("In Takraw Wong, each pair plays for up to…", "ในตะกร้อวง แต่ละคู่เล่นได้ไม่เกิน…", [("10 minutes", "10 นาที"), ("1 minute", "1 นาที"), ("1 hour", "1 ชั่วโมง"), ("30 seconds", "30 วินาที")],
      "Each pair plays for up to 10 minutes.", "แต่ละคู่เล่นได้ไม่เกิน 10 นาที", S15),
    B("Physical fitness means…", "สมรรถภาพทางกายหมายถึง…", [("doing activities well without getting too tired", "ทำกิจกรรมได้ดีโดยไม่เหนื่อยเกินไป"), ("never exercising", "ไม่ออกกำลังกายเลย"), ("being tall", "ตัวสูง"), ("eating a lot", "กินมาก")],
      "It means doing activities well without getting too tired.", "หมายถึงการทำกิจกรรมได้ดีโดยไม่เหนื่อยเกินไป", S16),
    B("Picking up objects tests…", "วิ่งเก็บของทดสอบ…", [("agility", "ความคล่องแคล่ว"), ("flexibility", "ความอ่อนตัว"), ("muscle strength", "ความแข็งแรงของกล้ามเนื้อ"), ("hearing", "การได้ยิน")],
      "Picking up objects tests agility.", "วิ่งเก็บของทดสอบความคล่องแคล่ว", S16),
    B("Before a fitness test, you should first…", "ก่อนทดสอบสมรรถภาพ ควร…ก่อน", [("have a health check-up", "ตรวจสุขภาพ"), ("eat a big meal", "กินอาหารมื้อใหญ่"), ("stay up late", "นอนดึก"), ("skip school", "ขาดเรียน")],
      "Have a health check-up first.", "ตรวจสุขภาพก่อน", S16),
    B("Which activity builds strength?", "กิจกรรมใดช่วยพัฒนาความแข็งแรง", [("push-ups", "วิดพื้น"), ("sleeping", "นอนหลับ"), ("watching TV", "ดูโทรทัศน์"), ("reading", "อ่านหนังสือ")],
      "Push-ups build strength.", "การวิดพื้นช่วยพัฒนาความแข็งแรง", S16),
]

for en, th in {"Chapter 13: Athletics": "บทที่ 13: กรีฑา", "Athletics": "กรีฑา",
               "Chapter 14: Volleyball": "บทที่ 14: วอลเลย์บอล", "Volleyball": "วอลเลย์บอล",
               "Chapter 15: Sepak Takraw": "บทที่ 15: เซปักตะกร้อ", "Sepak Takraw": "เซปักตะกร้อ",
               "Chapter 16: Physical Fitness": "บทที่ 16: สมรรถภาพทางกาย", "Fitness": "สมรรถภาพทางกาย",
               "Sports and Physical Fitness": "กีฬาและสมรรถภาพทางกาย",
               "Inside kick": "เดาะข้างเท้าด้านใน", "Outside kick": "เดาะข้างเท้าด้านนอก",
               "Front foot kick": "เดาะหลังเท้า", "Playing with knee": "เดาะด้วยเข่า"}.items():
    T(en, th)

build(U, "Sports and Physical Fitness", "Book p.113 to 147", [ch13, ch14, ch15, ch16], bank)
