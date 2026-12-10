"""Builds Unit 5 (Physical Activities: Chapters 8 to 12).

Run:  python3 tools/build_unit05.py
Source: Super Work-Textbook Health and PE P.6 (answer key edition), book pages 76 to 112. Teaching text in our own words.
Song lyrics are NOT copied: only the song titles and the kinds of moves.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from checks import T  # noqa: E402
from kit import B, L, M, Q, W, X, build, sort  # noqa: E402

U = "05"
TALK = ("Talk about this with your class and T. Roy.", "คุยเรื่องนี้กับเพื่อนในห้องและครูรอย")
PE = ("Do this in the PE lesson with T. Roy. Your classmates score you: 4 = Excellent, 3 = Good, 2 = Fair, 1 = Needs improvement.", "ทำในคาบพลศึกษากับครูรอย เพื่อนจะให้คะแนน: 4 = ดีมาก 3 = ดี 2 = พอใช้ 1 = ต้องปรับปรุง")

# ------------------------------------------------------------------ CHAPTER 8
ch8 = {
    "id": "ch8", "title": "Chapter 8: Physical Movements", "short": "Movements", "pages": "Book p.76 to 83",
    "learn": [
        L("Welcome", "Welcome to Unit 5: Physical Activities!", "ยินดีต้อนรับสู่หน่วยที่ 5: กิจกรรมทางกาย", page="📖 p.76", lines=[
            ("💪 3 kinds of movement, and how exercise keeps us healthy", "💪 การเคลื่อนไหว 3 แบบ และการออกกำลังกายช่วยให้สุขภาพดีอย่างไร"),
            ("🎵 Rhythmic exercise with music", "🎵 กิจกรรมเข้าจังหวะ"),
            ("🤸 Basic gymnastics (flexibility exercises)", "🤸 กายบริหารเบื้องต้น (ยืดหยุ่นพื้นฐาน)"),
            ("🏃 Relay races and sports games", "🏃 เกมวิ่งเปรี้ยวและเกมกีฬา"),
            ("♟️ Recreational activities like Thai chess", "♟️ กิจกรรมนันทนาการ เช่น หมากรุกไทย"),
        ]),
        L("Learn", "3 types of movement", "การเคลื่อนไหว 3 ประเภท", page="📖 p.78", lines=[
            ("💥 <b>Strength movement</b>: using muscle power to throw, pull, push, hit or kick.", "💥 การเคลื่อนไหวแบบใช้แรง: ใช้พลังกล้ามเนื้อเพื่อขว้าง ดึง ผลัก ตี หรือเตะ"),
            ("🔋 <b>Endurance movement</b>: muscles keep controlling the weight of your body or an object, like jumping, dancing or catching a ball.", "🔋 การเคลื่อนไหวแบบใช้ความอดทน: กล้ามเนื้อควบคุมน้ำหนักร่างกายหรือสิ่งของต่อเนื่อง เช่น กระโดด เต้น หรือรับลูกบอล"),
            ("⚖️ <b>Balancing movement</b>: keeping your body steady without falling, like walking on a beam or standing on one leg.", "⚖️ การเคลื่อนไหวแบบทรงตัว: ทำให้ร่างกายมั่นคงไม่ล้ม เช่น เดินบนคานทรงตัวหรือยืนขาเดียว"),
        ]),
        L("Learn", "Movements in sports", "การเคลื่อนไหวในกีฬา", page="📖 p.79", lines=[
            ("Games and sports need special movements and more power than everyday life.", "เกมและกีฬาต้องใช้การเคลื่อนไหวพิเศษและแรงมากกว่าชีวิตประจำวัน"),
            ("🤸 <b>Gymnastics</b> needs balance and flexibility.", "🤸 ยิมนาสติก ต้องใช้การทรงตัวและความยืดหยุ่น"),
            ("🏃 <b>Running (track)</b> needs muscle endurance.", "🏃 การวิ่ง ต้องใช้ความอดทนของกล้ามเนื้อ"),
            ("🏐 <b>Volleyball</b> needs strength to serve and hit the ball.", "🏐 วอลเลย์บอล ต้องใช้แรงในการเสิร์ฟและตีลูก"),
            ("When you know which movement a sport needs, you can practise the right way and get better.", "เมื่อรู้ว่ากีฬานั้นต้องใช้การเคลื่อนไหวแบบใด ก็ฝึกได้ถูกวิธีและเก่งขึ้น"),
        ]),
        L("Learn", "FITT: how to exercise", "หลัก FITT ในการออกกำลังกาย", page="📖 p.80", table=[
            ["Letter<br>ตัวอักษร", "Meaning<br>ความหมาย"],
            ["F = Frequency<br>ความบ่อย", "exercise at least 3 to 5 times a week<br>ออกกำลังกายอย่างน้อยสัปดาห์ละ 3 ถึง 5 ครั้ง"],
            ["I = Intensity<br>ความหนัก", "hard enough to feel tired, breathe faster, sweat and raise your heart rate<br>หนักพอให้รู้สึกเหนื่อย หายใจเร็วขึ้น เหงื่อออก และหัวใจเต้นเร็วขึ้น"],
            ["T = Time<br>เวลา", "warm up 5 to 10 minutes, then exercise at least 20 minutes, then rest 5 to 10 minutes<br>อบอุ่นร่างกาย 5 ถึง 10 นาที ออกกำลังกายอย่างน้อย 20 นาที แล้วพัก 5 ถึง 10 นาที"],
            ["T = Type<br>ประเภท", "choose exercise that suits your interests, gender and age<br>เลือกการออกกำลังกายที่เหมาะกับความสนใจ เพศ และวัย"],
        ]),
        L("Learn", "Why exercise?", "ทำไมต้องออกกำลังกาย", page="📖 p.81", lines=[
            ("🌱 Helps your body grow and get stronger", "🌱 ช่วยให้ร่างกายเจริญเติบโตและแข็งแรง"),
            ("✨ Improves how you look and feel", "✨ ทำให้บุคลิกภาพดีขึ้น"),
            ("😊 Makes you happy and cheerful", "😊 ทำให้สนุกสนานร่าเริง"),
            ("🧠 Builds problem-solving and decision-making skills", "🧠 พัฒนาทักษะการแก้ปัญหาและการตัดสินใจ"),
            ("🧑‍🤝‍🧑 Teaches you to be a good leader and a good follower", "🧑‍🤝‍🧑 ฝึกการเป็นผู้นำและผู้ตามที่ดี"),
            ("😌 Reduces stress from school and work", "😌 ลดความเครียดจากการเรียนและการทำงาน"),
        ]),
    ],
    "words": [
        W("strength", "ความแข็งแรง กำลัง", "The power of your muscles.", "พลังของกล้ามเนื้อ", "Kicking a ball needs strength.", "การเตะลูกบอลต้องใช้กำลัง", emoji="💥"),
        W("endurance", "ความอดทน", "Being able to keep moving for a long time.", "ความสามารถในการเคลื่อนไหวต่อเนื่องได้นาน", "Running far needs endurance.", "การวิ่งระยะไกลต้องใช้ความอดทน", emoji="🔋"),
        W("balance", "การทรงตัว", "Keeping your body steady so you don't fall.", "ทำให้ร่างกายมั่นคงไม่ล้ม", "Stand on one leg to practise balance.", "ยืนขาเดียวเพื่อฝึกการทรงตัว", emoji="⚖️"),
        W("flexibility", "ความยืดหยุ่น", "Being able to bend and stretch easily.", "ความสามารถในการงอและยืดตัวได้ง่าย", "Gymnasts have great flexibility.", "นักยิมนาสติกมีความยืดหยุ่นมาก", emoji="🤸"),
        W("frequency", "ความบ่อย", "How often you do something.", "จำนวนครั้งที่ทำบางสิ่ง", "Frequency: exercise 3 to 5 times a week.", "ความบ่อย: ออกกำลังกายสัปดาห์ละ 3 ถึง 5 ครั้ง", emoji="📅"),
        W("intensity", "ความหนัก", "How hard you work.", "ความหนักของการทำงาน", "High intensity makes you sweat.", "ความหนักสูงทำให้เหงื่อออก", emoji="🔥"),
        W("warm up", "อบอุ่นร่างกาย", "Light exercise before hard exercise, to get your body ready.", "การออกกำลังกายเบา ๆ ก่อนออกกำลังกายหนัก เพื่อเตรียมร่างกาย", "Always warm up for 5 to 10 minutes.", "อบอุ่นร่างกาย 5 ถึง 10 นาทีทุกครั้ง", pos="verb", emoji="🔆"),
    ],
    "match": [
        M("throwing a ball", "การขว้างลูกบอล", "strength movement", "การเคลื่อนไหวแบบใช้แรง"),
        M("standing on one leg", "การยืนขาเดียว", "balancing movement", "การเคลื่อนไหวแบบทรงตัว"),
        M("catching a ball", "การรับลูกบอล", "endurance movement", "การเคลื่อนไหวแบบใช้ความอดทน"),
        M("Frequency", "ความบ่อย", "3 to 5 times a week", "สัปดาห์ละ 3 ถึง 5 ครั้ง"),
        M("Time", "เวลา", "at least 20 minutes", "อย่างน้อย 20 นาที"),
        M("gymnastics", "ยิมนาสติก", "balance and flexibility", "การทรงตัวและความยืดหยุ่น"),
    ],
    "sort": sort(("Which kind of movement?", "การเคลื่อนไหวแบบใด"), [("💥 Strength", "ใช้แรง"), ("🔋 Endurance", "ความอดทน"), ("⚖️ Balance", "ทรงตัว")], [
        ("Kicking a football", "เตะฟุตบอล", 0, "Kicking uses muscle power.", "การเตะใช้พลังกล้ามเนื้อ"),
        ("Walking on a beam", "เดินบนคานทรงตัว", 2, "You must keep steady and not fall.", "ต้องทรงตัวไม่ให้ล้ม"),
        ("Pushing a heavy box", "ผลักกล่องหนัก", 0, "Pushing uses muscle power.", "การผลักใช้พลังกล้ามเนื้อ"),
        ("Dancing for a whole song", "เต้นจนจบเพลง", 1, "Your muscles keep working for a long time.", "กล้ามเนื้อทำงานต่อเนื่องเป็นเวลานาน"),
        ("Standing on one leg", "ยืนขาเดียว", 2, "This is balance.", "นี่คือการทรงตัว"),
        ("Jumping again and again", "กระโดดซ้ำ ๆ", 1, "Your legs control your body weight again and again.", "ขาควบคุมน้ำหนักร่างกายซ้ำ ๆ"),
        ("Carrying a book on your head", "วางหนังสือบนศีรษะแล้วเดิน", 2, "You must balance the book.", "ต้องทรงตัวไม่ให้หนังสือตก"),
        ("Throwing a ball far", "ขว้างลูกบอลไกล", 0, "Throwing uses muscle power.", "การขว้างใช้พลังกล้ามเนื้อ"),
    ]),
    "quiz": [
        Q("Kicking a ball is a…", "การเตะลูกบอลเป็น…", [("strength movement", "การเคลื่อนไหวแบบใช้แรง"), ("balancing movement", "การเคลื่อนไหวแบบทรงตัว"), ("rest", "การพักผ่อน"), ("sleeping movement", "การนอน")],
          "Kicking is a strength movement: it uses muscle power.", "การเตะเป็นการเคลื่อนไหวแบบใช้แรง ใช้พลังกล้ามเนื้อ"),
        Q("Standing on one leg is a…", "การยืนขาเดียวเป็น…", [("balancing movement", "การเคลื่อนไหวแบบทรงตัว"), ("strength movement", "การเคลื่อนไหวแบบใช้แรง"), ("endurance race", "การแข่งความอดทน"), ("throwing skill", "ทักษะการขว้าง")],
          "Standing on one leg is a balancing movement.", "การยืนขาเดียวเป็นการเคลื่อนไหวแบบทรงตัว"),
        Q("How often should you exercise?", "ควรออกกำลังกายบ่อยแค่ไหน", [("3 to 5 times a week", "สัปดาห์ละ 3 ถึง 5 ครั้ง"), ("once a year", "ปีละครั้ง"), ("once a month", "เดือนละครั้ง"), ("never", "ไม่ต้องออกเลย")],
          "Exercise 3 to 5 times a week.", "ออกกำลังกายสัปดาห์ละ 3 ถึง 5 ครั้ง"),
        Q("How long should you warm up?", "ควรอบอุ่นร่างกายนานเท่าไร", [("5 to 10 minutes", "5 ถึง 10 นาที"), ("1 second", "1 วินาที"), ("2 hours", "2 ชั่วโมง"), ("no warm-up", "ไม่ต้องอบอุ่นร่างกาย")],
          "Warm up for 5 to 10 minutes.", "อบอุ่นร่างกาย 5 ถึง 10 นาที"),
        Q("You should exercise for at least…", "ควรออกกำลังกายอย่างน้อย…", [("20 minutes", "20 นาที"), ("2 minutes", "2 นาที"), ("5 seconds", "5 วินาที"), ("4 hours", "4 ชั่วโมง")],
          "Exercise for at least 20 minutes.", "ออกกำลังกายอย่างน้อย 20 นาที"),
        Q("In FITT, the I means…", "ในหลัก FITT ตัว I หมายถึง…", [("Intensity", "ความหนัก"), ("Ice", "น้ำแข็ง"), ("Idea", "ความคิด"), ("Inside", "ข้างใน")],
          "I means Intensity: how hard you exercise.", "I หมายถึง ความหนัก คือออกกำลังกายหนักแค่ไหน"),
        Q("Which sport needs balance and flexibility most?", "กีฬาใดต้องใช้การทรงตัวและความยืดหยุ่นมากที่สุด", [("gymnastics", "ยิมนาสติก"), ("chess", "หมากรุก"), ("darts", "ปาเป้า"), ("fishing", "ตกปลา")],
          "Gymnastics needs balance and flexibility.", "ยิมนาสติกต้องใช้การทรงตัวและความยืดหยุ่น"),
        Q("Which is a benefit of exercise?", "ข้อใดเป็นประโยชน์ของการออกกำลังกาย", [("reduces stress", "ลดความเครียด"), ("makes you weaker", "ทำให้อ่อนแอลง"), ("makes you sad", "ทำให้เศร้า"), ("stops growth", "หยุดการเจริญเติบโต")],
          "Exercise reduces stress and makes you happy.", "การออกกำลังกายลดความเครียดและทำให้มีความสุข"),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 77, ("What types of movement can you see in the pictures?", "นักเรียนเห็นการเคลื่อนไหวแบบใดบ้างในภาพ"), kind="class", classNote=TALK),
    ] + [
        X((f"Activity 1: Picture {n}", f"กิจกรรมที่ 1: ภาพที่ {n}"), 82, (q, qt), choices=["Strength", "Endurance", "Balancing"], right=r,
          answer=(a, at), why=(why, wt), key=True)
        for n, q, qt, r, a, at, why, wt in [
            (1, "Picture 1: two children hold hands and pull against each other. Which type of movement is it?", "ภาพที่ 1: เด็กสองคนจับมือกันแล้วดึงกัน เป็นการเคลื่อนไหวแบบใด", 1, "Endurance movement", "การเคลื่อนไหวแบบใช้ความอดทน", "Their muscles must keep holding against each other.", "กล้ามเนื้อต้องออกแรงต้านกันต่อเนื่อง"),
            (2, "Picture 2: a girl stands on one leg with her arms out. Which type of movement is it?", "ภาพที่ 2: เด็กหญิงยืนขาเดียวกางแขน เป็นการเคลื่อนไหวแบบใด", 2, "Balancing movement", "การเคลื่อนไหวแบบทรงตัว", "She must stay steady without falling.", "เธอต้องทรงตัวไม่ให้ล้ม"),
            (3, "Picture 3: a girl throws a ball. Which type of movement is it?", "ภาพที่ 3: เด็กหญิงขว้างลูกบอล เป็นการเคลื่อนไหวแบบใด", 0, "Strength movement", "การเคลื่อนไหวแบบใช้แรง", "Throwing uses muscle power.", "การขว้างใช้พลังกล้ามเนื้อ"),
            (4, "Picture 4: a boy balances his body on his hands (Hok-Kob). Which type of movement is it?", "ภาพที่ 4: เด็กชายทรงตัวด้วยมือ (หกกบ) เป็นการเคลื่อนไหวแบบใด", 2, "Balancing movement", "การเคลื่อนไหวแบบทรงตัว", "He must keep his body steady on his hands.", "เขาต้องทรงตัวบนมือให้มั่นคง"),
            (5, "Picture 5: a boy kicks a ball. Which type of movement is it?", "ภาพที่ 5: เด็กชายเตะลูกบอล เป็นการเคลื่อนไหวแบบใด", 0, "Strength movement", "การเคลื่อนไหวแบบใช้แรง", "Kicking uses muscle power.", "การเตะใช้พลังกล้ามเนื้อ"),
            (6, "Picture 6: a girl does frog jumps again and again. Which type of movement is it?", "ภาพที่ 6: เด็กหญิงกระโดดกบซ้ำ ๆ เป็นการเคลื่อนไหวแบบใด", 1, "Endurance movement", "การเคลื่อนไหวแบบใช้ความอดทน", "Her legs keep controlling her body weight again and again.", "ขาของเธอต้องควบคุมน้ำหนักตัวซ้ำ ๆ"),
        ]
    ] + [
        X(("Activity 2: One-legged Rabbit", "กิจกรรมที่ 2: กระต่ายขาเดียว"), 83, ("In the game One-legged Rabbit, how does the rabbit use strength, endurance and balance?", "ในเกมกระต่ายขาเดียว กระต่ายใช้แรง ความอดทน และการทรงตัวอย่างไร"), kind="open",
          answer=("Strength: the rabbit does one-legged jumps to tag the other team. Endurance: it carries its own body weight while jumping. Balance: it keeps the other foot off the ground without falling.", "แรง: กระต่ายกระโดดขาเดียวไปแตะผู้เล่นฝ่ายตรงข้าม ความอดทน: ควบคุมน้ำหนักตัวขณะกระโดด การทรงตัว: ไม่ให้อีกขาแตะพื้นและไม่ล้ม"), key=True),
        X(("Activity 3: Frequency", "กิจกรรมที่ 3: ความบ่อย"), 83, ("What is the benefit of the principle Frequency?", "หลักความบ่อยมีประโยชน์อย่างไร"),
          answer=("Exercising regularly helps the body get used to exercise without getting too tired.", "การออกกำลังกายสม่ำเสมอทำให้ร่างกายปรับตัวได้โดยไม่เหนื่อยมาก"), key=True),
        X(("Activity 3: Intensity", "กิจกรรมที่ 3: ความหนัก"), 83, ("What is the benefit of the principle Intensity?", "หลักความหนักมีประโยชน์อย่างไร"),
          answer=("It makes your body stronger.", "ทำให้ร่างกายแข็งแรงขึ้น"), key=True),
        X(("Activity 3: Time", "กิจกรรมที่ 3: เวลา"), 83, ("What is the benefit of the principle Time?", "หลักเวลามีประโยชน์อย่างไร"),
          answer=("It increases your body's ability to exercise.", "เพิ่มความสามารถของร่างกายในการออกกำลังกาย"), key=True),
        X(("Activity 3: Type", "กิจกรรมที่ 3: ประเภท"), 83, ("What is the benefit of the principle Type?", "หลักประเภทมีประโยชน์อย่างไร"),
          answer=("It gives you motivation to exercise and reduces injuries.", "ทำให้มีแรงจูงใจในการออกกำลังกายและลดการบาดเจ็บ"), key=True),
    ],
}

# ------------------------------------------------------------------ CHAPTER 9
ch9 = {
    "id": "ch9", "title": "Chapter 9: Rhythmic Exercises", "short": "Rhythmic Exercise", "pages": "Book p.84 to 94",
    "learn": [
        L("Learn", "What is rhythmic exercise?", "กิจกรรมเข้าจังหวะคืออะไร", page="📖 p.85", lines=[
            ("<b>Rhythmic exercise</b> means moving your body in time with the music.", "กิจกรรมเข้าจังหวะ คือการเคลื่อนไหวร่างกายให้เข้ากับจังหวะเพลง"),
            ("It helps your nerves and muscles work together.", "ช่วยให้ระบบประสาทและกล้ามเนื้อทำงานประสานกัน"),
            ("It makes your movements more active, helps you work with others and helps you think creatively.", "ทำให้เคลื่อนไหวคล่องแคล่วขึ้น ทำงานร่วมกับผู้อื่นได้ดี และคิดสร้างสรรค์"),
            ("Start with simple steps, then try harder ones.", "เริ่มจากท่าง่าย ๆ ก่อน แล้วค่อยฝึกท่าที่ยากขึ้น"),
        ]),
        L("Song", "Song 1: \"Ground Gee La\"", "เพลงที่ 1: กราวกีฬา", page="📖 p.85 to 88", lines=[
            ("A Thai song about being a good sport: play fair, be strong, and win or lose with a smile.", "เพลงไทยเกี่ยวกับความมีน้ำใจนักกีฬา เล่นอย่างยุติธรรม แข็งแรง และรู้แพ้รู้ชนะ"),
            ("Moves: tap your feet, march, punch and raise your arms with each line, and repeat the chorus moves.", "ท่าทาง: ย่ำเท้า เดิน ชกและยกแขนตามแต่ละท่อน และทำท่าท่อนสร้อยซ้ำ"),
            ("Look at the pictures on pages 86 to 88 for every position.", "ดูภาพทุกท่าในหนังสือหน้า 86 ถึง 88"),
        ], note=("We sing and dance this together in class 🎵", "เราจะร้องและเต้นเพลงนี้ด้วยกันในห้องเรียน 🎵")),
        L("Song", "Song 2: \"Jab Mue Gan Wai\" (Hold Hands Together)", "เพลงที่ 2: จับมือกันไว้", page="📖 p.89 to 93", lines=[
            ("A Thai song about friends helping each other reach their dreams.", "เพลงไทยเกี่ยวกับเพื่อนที่ช่วยเหลือกันเพื่อไปถึงความฝัน"),
            ("Make two circles: the inner circle moves counter-clockwise, the outer circle moves clockwise.", "ตั้งวงกลม 2 วง วงในเดินทวนเข็มนาฬิกา วงนอกเดินตามเข็มนาฬิกา"),
            ("Moves: step forward, face your partner, clap hands, hold hands, walk arm in arm, tap your toes and slide your feet.", "ท่าทาง: ก้าวไปข้างหน้า หันหน้าเข้าหาคู่ ตบมือ จับมือ เดินคล้องแขน แตะปลายเท้า และสไลด์เท้า"),
        ], note=("We sing and dance this together in class 🎵", "เราจะร้องและเต้นเพลงนี้ด้วยกันในห้องเรียน 🎵")),
    ],
    "words": [
        W("rhythm", "จังหวะ", "The regular beat in music.", "จังหวะที่สม่ำเสมอในเพลง", "Clap your hands to the rhythm.", "ตบมือตามจังหวะ", emoji="🥁"),
        W("clockwise", "ตามเข็มนาฬิกา", "Moving the same way as a clock's hands.", "เคลื่อนที่ไปทางเดียวกับเข็มนาฬิกา", "The outer circle walks clockwise.", "วงนอกเดินตามเข็มนาฬิกา", pos="adverb", emoji="🔃"),
        W("counter-clockwise", "ทวนเข็มนาฬิกา", "Moving the opposite way to a clock's hands.", "เคลื่อนที่ไปทางตรงข้ามกับเข็มนาฬิกา", "The inner circle walks counter-clockwise.", "วงในเดินทวนเข็มนาฬิกา", pos="adverb", emoji="🔄"),
        W("chorus", "ท่อนสร้อย", "The part of a song that is repeated.", "ส่วนของเพลงที่ร้องซ้ำ", "Repeat the moves in the chorus.", "ทำท่าซ้ำในท่อนสร้อย", emoji="🎶"),
        W("teamwork", "การทำงานเป็นทีม", "Working well together in a group.", "การทำงานร่วมกันเป็นกลุ่มได้ดี", "Rhythmic exercise needs teamwork.", "กิจกรรมเข้าจังหวะต้องอาศัยการทำงานเป็นทีม", emoji="🤝"),
    ],
    "match": [
        M("rhythm", "จังหวะ", "the beat of the music", "จังหวะของเพลง"),
        M("clockwise", "ตามเข็มนาฬิกา", "outer circle direction", "ทิศทางของวงนอก"),
        M("counter-clockwise", "ทวนเข็มนาฬิกา", "inner circle direction", "ทิศทางของวงใน"),
        M("chorus", "ท่อนสร้อย", "the repeated part", "ส่วนที่ร้องซ้ำ"),
        M("Ground Gee La", "กราวกีฬา", "a song about being a good sport", "เพลงเกี่ยวกับน้ำใจนักกีฬา"),
    ],
    "quiz": [
        Q("Rhythmic exercise means moving your body…", "กิจกรรมเข้าจังหวะ คือการเคลื่อนไหวร่างกาย…", [("in time with music", "ให้เข้ากับจังหวะเพลง"), ("without music", "โดยไม่มีเพลง"), ("only when sleeping", "เฉพาะตอนนอน"), ("very slowly only", "ช้ามากเท่านั้น")],
          "It means moving in time with music.", "คือการเคลื่อนไหวให้เข้ากับจังหวะเพลง"),
        Q("Rhythmic exercise helps which two systems work together?", "กิจกรรมเข้าจังหวะช่วยให้ระบบใด 2 ระบบทำงานประสานกัน", [("nerves and muscles", "ประสาทและกล้ามเนื้อ"), ("teeth and hair", "ฟันและเส้นผม"), ("stomach and liver", "กระเพาะและตับ"), ("eyes and nails", "ตาและเล็บ")],
          "It helps the nerves and muscles work together.", "ช่วยให้ระบบประสาทและกล้ามเนื้อทำงานประสานกัน"),
        Q("When you learn a rhythmic exercise, start with…", "เมื่อฝึกกิจกรรมเข้าจังหวะ ควรเริ่มจาก…", [("simple steps", "ท่าง่าย ๆ"), ("the hardest moves", "ท่าที่ยากที่สุด"), ("no warm-up", "ไม่อบอุ่นร่างกาย"), ("the end of the song", "ท้ายเพลง")],
          "Start with simple steps, then try harder ones.", "เริ่มจากท่าง่าย ๆ แล้วค่อยฝึกท่าที่ยากขึ้น"),
        Q("In \"Jab Mue Gan Wai\", the inner circle moves…", "ในเพลงจับมือกันไว้ วงในเคลื่อนที่…", [("counter-clockwise", "ทวนเข็มนาฬิกา"), ("clockwise", "ตามเข็มนาฬิกา"), ("up and down", "ขึ้นลง"), ("not at all", "ไม่เคลื่อนที่")],
          "The inner circle moves counter-clockwise.", "วงในเคลื่อนที่ทวนเข็มนาฬิกา"),
        Q("Which is a benefit of rhythmic exercise?", "ข้อใดเป็นประโยชน์ของกิจกรรมเข้าจังหวะ", [("working better with others", "ทำงานร่วมกับผู้อื่นได้ดีขึ้น"), ("feeling lonely", "รู้สึกเหงา"), ("getting lazy", "ขี้เกียจขึ้น"), ("hearing loss", "สูญเสียการได้ยิน")],
          "It helps with working better with others and thinking creatively.", "ช่วยให้ทำงานร่วมกับผู้อื่นได้ดีขึ้นและคิดสร้างสรรค์"),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 84, ("From the pictures, which ones are rhythmic exercises?", "จากภาพ ภาพใดเป็นกิจกรรมเข้าจังหวะ"), kind="class", classNote=TALK),
        X(("Activity 1", "กิจกรรมที่ 1"), 94, ("In groups, perform \"Ground Gee La\" and \"Jab Mue Gan Wai\" in front of the class. Classmates score harmony, correctness, teamwork, unity and fun.", "แบ่งกลุ่มแสดงเพลงกราวกีฬาและจับมือกันไว้หน้าชั้น เพื่อนให้คะแนนความพร้อมเพรียง ความถูกต้อง การทำงานเป็นทีม ความสามัคคี และความสนุก"), kind="class", classNote=PE),
        X(("Activity 2", "กิจกรรมที่ 2"), 94, ("Draw a mind map of the benefits of rhythmic exercise.", "เขียนแผนผังความคิดแสดงประโยชน์ของกิจกรรมเข้าจังหวะ"), kind="open",
          answer=("It helps the nerves and muscles work together, makes movements more active, helps you work better with others and helps you think creatively.", "ช่วยให้ระบบประสาทและกล้ามเนื้อทำงานประสานกัน เคลื่อนไหวคล่องแคล่วขึ้น ทำงานร่วมกับผู้อื่นได้ดีขึ้น และคิดสร้างสรรค์"), key=True),
    ],
}

# ------------------------------------------------------------------ CHAPTER 10
ch10 = {
    "id": "ch10", "title": "Chapter 10: Basic Flexibility Exercises", "short": "Gymnastics", "pages": "Book p.95 to 100",
    "learn": [
        L("Learn", "What are basic flexibility exercises?", "กายบริหารแบบยืดหยุ่นพื้นฐานคืออะไร", page="📖 p.96", lines=[
            ("They are the first steps of gymnastics. They need <b>strength</b>, <b>flexibility</b>, <b>balance</b>, and nerves and muscles working together.", "เป็นขั้นแรกของยิมนาสติก ต้องใช้แรง ความยืดหยุ่น การทรงตัว และระบบประสาทกับกล้ามเนื้อที่ทำงานประสานกัน"),
        ]),
        L("Safe", "7 safety rules", "กฎความปลอดภัย 7 ข้อ", page="📖 p.97", lines=[
            ("1) Check that the place and the mats are safe.", "1) ตรวจดูว่าสถานที่และเบาะปลอดภัย"),
            ("2) Warm up first.", "2) อบอุ่นร่างกายก่อน"),
            ("3) Follow the teacher's instructions carefully.", "3) ทำตามคำแนะนำของครูอย่างเคร่งครัด"),
            ("4) Move with care and concentration.", "4) ทำอย่างระมัดระวังและมีสมาธิ"),
            ("5) Check your own mistakes after training.", "5) ประเมินข้อผิดพลาดของตนเองหลังฝึก"),
            ("6) Keep practising to fix mistakes.", "6) ฝึกซ้ำเพื่อแก้ไขข้อผิดพลาด"),
            ("7) Put the equipment back after use.", "7) เก็บอุปกรณ์เข้าที่หลังใช้"),
        ]),
        L("Learn", "Rolling forward and backward", "ม้วนหน้าและม้วนหลัง", page="📖 p.97", lines=[
            ("<b>Rolling forward</b>: crouch, put both palms on the mat, tuck your chin, put the back of your head down, push with your feet and roll. Finish crouching.", "ม้วนหน้า: ย่อตัว วางมือทั้งสองบนเบาะ ก้มคาง วางท้ายทอยลง ถีบเท้าแล้วม้วนตัว จบในท่านั่งยอง"),
            ("<b>Rolling backward</b>: crouch with your back to the mat, hands by your ears with palms facing back, roll onto your back, swing your legs over and push with your hands to stand up.", "ม้วนหลัง: นั่งยองหันหลังให้เบาะ มือไว้ข้างหู หงายฝ่ามือไปข้างหลัง ม้วนตัวลงบนหลัง เหวี่ยงขาข้ามศีรษะ แล้วดันมือเพื่อลุกขึ้น"),
        ], note=("Only practise rolls on a mat with a teacher watching.", "ฝึกม้วนตัวบนเบาะและมีครูดูแลเท่านั้น")),
        L("Learn", "Hok-Kob and Hok-Sarm-Sao", "หกกบและหกสามเส้า", page="📖 p.98", lines=[
            ("🐸 <b>Hok-Kob (frog stand)</b>: crouch, put your palms on the floor between your knees, bend your elbows, rest your knees on them and slowly lift your feet. Balance on your hands.", "🐸 หกกบ: นั่งยอง วางมือบนพื้นระหว่างเข่า งอศอก วางเข่าบนศอก แล้วค่อย ๆ ยกเท้าขึ้น ทรงตัวด้วยมือ"),
            ("🔺 <b>Hok-Sarm-Sao (headstand)</b>: with a friend to help, put your head and hands down in a triangle, swing one leg up and then the other. Your friend holds your legs until you balance.", "🔺 หกสามเส้า: มีเพื่อนช่วย วางศีรษะและมือเป็นรูปสามเหลี่ยม เหวี่ยงขาขึ้นทีละข้าง เพื่อนจับขาไว้จนกว่าจะทรงตัวได้"),
        ]),
        L("Learn", "Human tower", "ต่อตัว", page="📖 p.99", lines=[
            ("A human tower needs good balance and teamwork, with at least 2 people.", "การต่อตัวต้องใช้การทรงตัวที่ดีและการทำงานเป็นทีม อย่างน้อย 2 คน"),
            ("👥 <b>Two-person tower</b>: the first person kneels on hands and knees with a flat back. The second person kneels on top, hands on the shoulders and knees on the hips.", "👥 ต่อตัว 2 คน: คนแรกคุกเข่าและวางมือ หลังตรง คนที่สองคุกเข่าอยู่ด้านบน มือจับไหล่และเข่าวางบนสะโพก"),
            ("👥👤 <b>Three-person tower</b>: two people kneel side by side; the third kneels on their backs.", "👥👤 ต่อตัว 3 คน: สองคนคุกเข่าเคียงกัน คนที่สามคุกเข่าอยู่บนหลังทั้งสองคน"),
        ], note=("The biggest, strongest person should be at the bottom.", "คนที่ตัวใหญ่และแข็งแรงที่สุดควรอยู่ด้านล่าง")),
    ],
    "words": [
        W("rolling forward", "ม้วนหน้า", "Rolling your body forward over your back on a mat.", "การม้วนตัวไปข้างหน้าบนเบาะ", "Tuck your chin for rolling forward.", "ก้มคางเมื่อม้วนหน้า", emoji="🔄"),
        W("rolling backward", "ม้วนหลัง", "Rolling your body backward on a mat.", "การม้วนตัวไปข้างหลังบนเบาะ", "Put your hands by your ears for rolling backward.", "วางมือข้างหูเมื่อม้วนหลัง", emoji="🔃"),
        W("Hok-Kob", "หกกบ", "A frog stand: balancing your body on your hands with knees on your elbows.", "การทรงตัวด้วยมือโดยวางเข่าบนศอก", "Raise your head to balance in Hok-Kob.", "เงยหน้าเพื่อช่วยทรงตัวในท่าหกกบ", emoji="🐸"),
        W("Hok-Sarm-Sao", "หกสามเส้า", "A headstand with your head and hands in a triangle.", "การตั้งศีรษะโดยวางศีรษะและมือเป็นรูปสามเหลี่ยม", "A friend helps you in Hok-Sarm-Sao.", "เพื่อนช่วยจับขาในท่าหกสามเส้า", emoji="🔺"),
        W("human tower", "ต่อตัว", "People balancing on each other to make a shape.", "การทรงตัวบนกันและกันให้เป็นรูปร่าง", "The strongest person is the base of the human tower.", "คนที่แข็งแรงที่สุดอยู่ด้านล่างของการต่อตัว", emoji="🧱"),
        W("mat", "เบาะ", "A soft, thick sheet on the floor for gymnastics.", "แผ่นหนานุ่มบนพื้นสำหรับยิมนาสติก", "Always practise rolls on a mat.", "ฝึกม้วนตัวบนเบาะเสมอ", emoji="🟩"),
    ],
    "match": [
        M("Hok-Kob", "หกกบ", "frog stand on hands", "ทรงตัวด้วยมือ"),
        M("Hok-Sarm-Sao", "หกสามเส้า", "headstand in a triangle", "ตั้งศีรษะรูปสามเหลี่ยม"),
        M("rolling forward", "ม้วนหน้า", "tuck chin, roll ahead", "ก้มคาง ม้วนไปข้างหน้า"),
        M("rolling backward", "ม้วนหลัง", "hands by ears, roll back", "มือข้างหู ม้วนไปข้างหลัง"),
        M("human tower", "ต่อตัว", "strongest at the bottom", "คนแข็งแรงที่สุดอยู่ล่าง"),
    ],
    "quiz": [
        Q("Before gymnastics, you should first…", "ก่อนเล่นยิมนาสติก ควร…ก่อน", [("warm up", "อบอุ่นร่างกาย"), ("eat a big meal", "กินอาหารมื้อใหญ่"), ("sleep", "นอนหลับ"), ("run home", "วิ่งกลับบ้าน")],
          "Always warm up first.", "อบอุ่นร่างกายก่อนเสมอ"),
        Q("Who should be at the bottom of a human tower?", "ใครควรอยู่ด้านล่างของการต่อตัว", [("the biggest, strongest person", "คนที่ตัวใหญ่และแข็งแรงที่สุด"), ("the smallest person", "คนที่ตัวเล็กที่สุด"), ("the teacher", "ครู"), ("nobody", "ไม่มีใคร")],
          "The biggest, strongest person should be at the bottom.", "คนที่ตัวใหญ่และแข็งแรงที่สุดควรอยู่ด้านล่าง"),
        Q("In Hok-Sarm-Sao, your head and hands make a…", "ในท่าหกสามเส้า ศีรษะและมือเป็นรูป…", [("triangle", "สามเหลี่ยม"), ("circle", "วงกลม"), ("square", "สี่เหลี่ยม"), ("line", "เส้นตรง")],
          "Your head and hands make a triangle.", "ศีรษะและมือเป็นรูปสามเหลี่ยม"),
        Q("In rolling forward, what should you do with your chin?", "ในการม้วนหน้า ควรทำอย่างไรกับคาง", [("tuck it in", "ก้มคางชิดอก"), ("lift it up high", "เงยคางขึ้นสูง"), ("put it on the mat first", "วางคางลงเบาะก่อน"), ("turn it to the side", "หันคางไปด้านข้าง")],
          "Tuck it in so the back of your head touches the mat.", "ก้มคางชิดอก ให้ท้ายทอยแตะเบาะ"),
        Q("After practice, you should…", "หลังฝึกเสร็จ ควร…", [("put the equipment back", "เก็บอุปกรณ์เข้าที่"), ("leave the mats out", "ทิ้งเบาะไว้"), ("break the equipment", "ทำอุปกรณ์เสีย"), ("hide the balls", "ซ่อนลูกบอล")],
          "Put the equipment back in its place.", "เก็บอุปกรณ์เข้าที่"),
        Q("Which basic flexibility exercise balances your body on your hands?", "ท่ายืดหยุ่นพื้นฐานใดทรงตัวด้วยมือ", [("Hok-Kob", "หกกบ"), ("rolling backward", "ม้วนหลัง"), ("rolling forward", "ม้วนหน้า"), ("walking", "การเดิน")],
          "Hok-Kob is a frog stand: you balance on your hands.", "หกกบคือการทรงตัวด้วยมือ"),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 95, ("What are the positions in the pictures called? Which ones fit in spaces 1 and 2?", "ท่าในภาพเรียกว่าอะไร ท่าใดอยู่ในช่องที่ 1 และ 2"), kind="class", classNote=TALK),
        X(("Activity 1", "กิจกรรมที่ 1"), 100, ("Pair up and perform the basic flexibility exercises. Score each other on correctness, agility, effort, responsibility and safety.", "จับคู่ฝึกท่ายืดหยุ่นพื้นฐาน แล้วให้คะแนนกันในด้านความถูกต้อง ความคล่องแคล่ว ความตั้งใจ ความรับผิดชอบ และความปลอดภัย"), kind="class", classNote=PE),
        X(("Activity 2: Picture 1", "กิจกรรมที่ 2: ภาพที่ 1"), 100, ("Picture 1: a boy crouches with his knees resting on his bent elbows. Name the activity and say how to do it.", "ภาพที่ 1: เด็กชายนั่งยองวางเข่าบนศอกที่งอ บอกชื่อท่าและวิธีทำ"),
          answer=("Hok-Kob. Put both palms on the floor, bend your elbows a bit and rest your knees on them. Gently lift both feet and balance on your arms.", "หกกบ วางฝ่ามือทั้งสองบนพื้น งอศอกเล็กน้อยแล้ววางเข่าบนศอก ค่อย ๆ ยกเท้าขึ้นและทรงตัวด้วยแขน"), key=True),
        X(("Activity 2: Picture 2", "กิจกรรมที่ 2: ภาพที่ 2"), 100, ("Picture 2: a boy puts his hands down in front and tucks his head to roll ahead. Name the activity and say how to do it.", "ภาพที่ 2: เด็กชายวางมือด้านหน้าและก้มศีรษะเพื่อม้วนไปข้างหน้า บอกชื่อท่าและวิธีทำ"),
          answer=("Rolling forward. Lower your body and put both palms on the floor. Touch the floor with your head and push your body forward with both feet.", "ม้วนหน้า ย่อตัวลงและวางฝ่ามือทั้งสองบนพื้น ให้ศีรษะแตะพื้นแล้วถีบเท้าดันตัวไปข้างหน้า"), key=True),
        X(("Activity 2: Picture 3", "กิจกรรมที่ 2: ภาพที่ 3"), 100, ("Picture 3: a girl crouches with her back to the mat and her hands by her ears. Name the activity and say how to do it.", "ภาพที่ 3: เด็กหญิงนั่งยองหันหลังให้เบาะ มืออยู่ข้างหู บอกชื่อท่าและวิธีทำ"),
          answer=("Rolling backward. Put both hands beside your ears, palms facing back. Lean back, touch the floor with your back and swing both legs up to roll backward.", "ม้วนหลัง วางมือข้างหู หงายฝ่ามือไปข้างหลัง เอนตัวไปข้างหลัง ให้หลังแตะพื้น แล้วเหวี่ยงขาขึ้นเพื่อม้วนไปข้างหลัง"), key=True),
    ],
}

# ------------------------------------------------------------------ CHAPTER 11
ch11 = {
    "id": "ch11", "title": "Chapter 11: Having Fun with Relay Races", "short": "Relay Races", "pages": "Book p.101 to 106",
    "learn": [
        L("Learn", "What is a relay race?", "เกมวิ่งเปรี้ยวหรือวิ่งผลัดคืออะไร", page="📖 p.102", lines=[
            ("In a <b>relay race</b>, team members take turns to finish a task. The first team to finish wins.", "ในการแข่งขันแบบผลัด สมาชิกในทีมผลัดกันทำภารกิจ ทีมที่ทำเสร็จก่อนชนะ"),
            ("It uses many movements: standing still, moving, and moving with equipment.", "ใช้การเคลื่อนไหวหลายแบบ ทั้งอยู่กับที่ เคลื่อนที่ และเคลื่อนที่พร้อมอุปกรณ์"),
            ("It builds teamwork and planning skills.", "ช่วยพัฒนาการทำงานเป็นทีมและทักษะการวางแผน"),
        ]),
        L("Safe", "Before you start", "ก่อนเริ่มเล่น", page="📖 p.102", lines=[
            ("Learn the rules well.", "เรียนรู้กติกาให้เข้าใจ"),
            ("Warm up.", "อบอุ่นร่างกาย"),
            ("Plan your team's strategy and follow the rules for safety.", "วางแผนกลยุทธ์ของทีม และเล่นตามกติกาเพื่อความปลอดภัย"),
            ("After the game, talk about mistakes and how to fix them.", "หลังเล่นจบ พูดคุยเรื่องข้อผิดพลาดและวิธีแก้ไข"),
        ]),
        L("Learn", "5 relay games", "เกมผลัด 5 เกม", page="📖 p.102 to 104", lines=[
            ("🐰 <b>Hop racing</b>: hands on hips, hop with both feet to a pole 8 meters away and back.", "🐰 กระโดดสองเท้า: มือท้าวสะเอว กระโดดสองเท้าไปที่เสาซึ่งอยู่ห่าง 8 เมตร แล้วกลับ"),
            ("⚽ <b>Zigzag dribbling</b>: dribble a ball in a zigzag through poles without hitting them.", "⚽ เลี้ยงลูกซิกแซก: เลี้ยงลูกบอลซิกแซกผ่านเสาโดยไม่ชน"),
            ("🥢 <b>Baton passing</b>: run to the pole and back, then pass the stick to the next player.", "🥢 ส่งไม้ผลัด: วิ่งไปที่เสาแล้วกลับมา ส่งไม้ให้ผู้เล่นคนต่อไป"),
            ("🏐 <b>Relay throwing</b>: run to a point and throw the ball back to the next player.", "🏐 ขว้างผลัด: วิ่งไปยังจุดที่กำหนดแล้วขว้างลูกกลับให้ผู้เล่นคนต่อไป"),
            ("🚧 <b>Cross-country passing</b>: carry a ball with two hands through 5 obstacles (rope, bench, cone, pole, tire) without dropping it.", "🚧 วิ่งผ่านเครื่องกีดขวาง: ถือลูกบอลด้วยสองมือผ่านเครื่องกีดขวาง 5 อย่าง (เชือก ม้านั่ง กรวย เสา ยางรถ) โดยไม่ทำลูกตก"),
        ]),
        L("Learn", "Sports games", "เกมกีฬา", page="📖 p.105", lines=[
            ("🟤 <b>Rattan ball over the net</b>: two sides pass a rattan ball over the net. Each side can touch it 3 times at most. The first side to 10 points wins. (Practice for sepak takraw.)", "🟤 ตะกร้อข้ามตาข่าย: สองฝ่ายส่งลูกตะกร้อข้ามตาข่าย แต่ละฝ่ายสัมผัสลูกได้ไม่เกิน 3 ครั้ง ฝ่ายที่ได้ 10 คะแนนก่อนชนะ (ฝึกพื้นฐานเซปักตะกร้อ)"),
            ("🏐 <b>Relay underhand handling</b>: carry the ball on your forearms (underhand) to a point and back without dropping it. (Practice for volleyball.)", "🏐 ผลัดเดาะลูกมือล่าง: ประคองลูกบอลด้วยท่ามือล่างไปยังจุดที่กำหนดแล้วกลับโดยไม่ทำลูกตก (ฝึกพื้นฐานวอลเลย์บอล)"),
        ]),
    ],
    "words": [
        W("relay", "การวิ่งผลัด", "A race where team members take turns.", "การแข่งขันที่สมาชิกในทีมผลัดกัน", "Our team won the relay!", "ทีมของเราชนะการวิ่งผลัด", emoji="🏃"),
        W("baton", "ไม้ผลัด", "The stick passed between runners in a relay.", "ไม้ที่ส่งต่อกันระหว่างนักวิ่งในการวิ่งผลัด", "Don't drop the baton.", "อย่าทำไม้ผลัดหล่น", emoji="🥢"),
        W("dribble", "เลี้ยงลูก", "To move a ball along with small kicks or bounces.", "การพาลูกไปด้วยการเตะเบา ๆ หรือการเด้งลูก", "Dribble the ball around the poles.", "เลี้ยงลูกอ้อมเสา", pos="verb", emoji="⚽"),
        W("obstacle", "เครื่องกีดขวาง", "Something in your way that you must go over, under or around.", "สิ่งที่ขวางทางซึ่งต้องข้าม ลอด หรืออ้อม", "Jump over the obstacle.", "กระโดดข้ามเครื่องกีดขวาง", emoji="🚧"),
        W("strategy", "กลยุทธ์", "A plan to win.", "แผนการเพื่อชนะ", "Plan a strategy with your team.", "วางกลยุทธ์ร่วมกับทีม", emoji="🧠"),
    ],
    "match": [
        M("hop racing", "กระโดดสองเท้า", "hands on hips, jump with both feet", "มือท้าวสะเอว กระโดดสองเท้า"),
        M("zigzag dribbling", "เลี้ยงลูกซิกแซก", "ball through the poles", "ลูกบอลผ่านเสา"),
        M("baton passing", "ส่งไม้ผลัด", "pass a stick", "ส่งไม้"),
        M("cross-country passing", "วิ่งผ่านเครื่องกีดขวาง", "5 obstacles", "เครื่องกีดขวาง 5 อย่าง"),
        M("rattan ball over the net", "ตะกร้อข้ามตาข่าย", "first to 10 points", "ได้ 10 คะแนนก่อน"),
        M("underhand handling", "เดาะลูกมือล่าง", "volleyball skill", "ทักษะวอลเลย์บอล"),
    ],
    "quiz": [
        Q("In a relay, who wins?", "ในการแข่งขันแบบผลัด ใครชนะ", [("the first team to finish", "ทีมที่ทำเสร็จก่อน"), ("the last team", "ทีมสุดท้าย"), ("the tallest player", "ผู้เล่นที่สูงที่สุด"), ("the teacher", "ครู")],
          "The first team to finish wins.", "ทีมที่ทำเสร็จก่อนชนะ"),
        Q("In hop racing, where are your hands?", "ในการกระโดดสองเท้า มืออยู่ที่ไหน", [("on your hips", "ท้าวสะเอว"), ("on the floor", "บนพื้น"), ("on your head", "บนศีรษะ"), ("holding a ball", "ถือลูกบอล")],
          "Put your hands on your hips.", "มือท้าวสะเอว"),
        Q("How far is the pole in hop racing?", "เสาในเกมกระโดดสองเท้าอยู่ห่างเท่าไร", [("8 meters", "8 เมตร"), ("1 meter", "1 เมตร"), ("50 meters", "50 เมตร"), ("100 meters", "100 เมตร")],
          "The pole is 8 meters away.", "เสาอยู่ห่าง 8 เมตร"),
        Q("Rattan ball over the net: how many touches can each side make?", "ตะกร้อข้ามตาข่าย: แต่ละฝ่ายสัมผัสลูกได้กี่ครั้ง", [("3 at most", "ไม่เกิน 3 ครั้ง"), ("10", "10 ครั้ง"), ("as many as you like", "กี่ครั้งก็ได้"), ("0", "0 ครั้ง")],
          "Each side can touch the ball 3 times at most.", "แต่ละฝ่ายสัมผัสลูกได้ไม่เกิน 3 ครั้ง"),
        Q("Relay underhand handling is practice for…", "ผลัดเดาะลูกมือล่างเป็นการฝึกพื้นฐานของ…", [("volleyball", "วอลเลย์บอล"), ("swimming", "ว่ายน้ำ"), ("chess", "หมากรุก"), ("running only", "วิ่งอย่างเดียว")],
          "Underhand handling is a key volleyball skill.", "การเดาะลูกมือล่างเป็นทักษะสำคัญของวอลเลย์บอล"),
        Q("Before a relay game, you should…", "ก่อนเล่นเกมผลัด ควร…", [("learn the rules and warm up", "เรียนรู้กติกาและอบอุ่นร่างกาย"), ("skip the warm-up", "ไม่อบอุ่นร่างกาย"), ("ignore the rules", "ไม่สนใจกติกา"), ("play alone", "เล่นคนเดียว")],
          "Learn the rules and warm up.", "เรียนรู้กติกาและอบอุ่นร่างกาย"),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 101, ("What is the name of the activity in the picture? How is it played?", "กิจกรรมในภาพชื่ออะไร เล่นอย่างไร"), kind="class", classNote=TALK),
        X(("Activity 1", "กิจกรรมที่ 1"), 106, ("In groups, play the relay races from the lesson. Other groups score you on rules, agility, fun, responsibility and unity.", "แบ่งกลุ่มเล่นเกมผลัดที่เรียน กลุ่มอื่นให้คะแนนด้านกติกา ความคล่องแคล่ว ความสนุก ความรับผิดชอบ และความสามัคคี"), kind="class", classNote=PE),
        X(("Activity 2", "กิจกรรมที่ 2"), 106, ("Choose one activity from the lesson and explain how to play it.", "เลือกกิจกรรม 1 อย่างจากบทเรียน แล้วอธิบายวิธีเล่น"), kind="open",
          answer=("Example: Baton passing. Line up behind the starting line. The first player holds the baton, runs to the pole and back, passes the baton to the next player and goes to the end of the line. The first team to finish wins.", "ตัวอย่าง: ส่งไม้ผลัด เข้าแถวหลังเส้นเริ่ม ผู้เล่นคนแรกถือไม้ วิ่งไปที่เสาแล้วกลับ ส่งไม้ให้คนต่อไปแล้วไปต่อท้ายแถว ทีมที่เสร็จก่อนชนะ")),
    ],
}

# ------------------------------------------------------------------ CHAPTER 12
ch12 = {
    "id": "ch12", "title": "Chapter 12: Recreational Activities", "short": "Recreation", "pages": "Book p.107 to 112",
    "learn": [
        L("Learn", "What is a recreational activity?", "กิจกรรมนันทนาการคืออะไร", page="📖 p.108", lines=[
            ("A <b>recreational activity</b> is something good you choose to do in your free time, like listening to music, gardening or feeding pets.", "กิจกรรมนันทนาการ คือสิ่งดี ๆ ที่เราเลือกทำในเวลาว่าง เช่น ฟังเพลง ทำสวน หรือให้อาหารสัตว์เลี้ยง"),
            ("It relaxes your body and mind and makes you happy.", "ทำให้ร่างกายและจิตใจผ่อนคลายและมีความสุข"),
        ]),
        L("Learn", "7 features of recreation", "ลักษณะของกิจกรรมนันทนาการ 7 ข้อ", page="📖 p.108", lines=[
            ("1) It is done in free time.", "1) ทำในเวลาว่าง"),
            ("2) People join because they want to.", "2) ผู้เข้าร่วมสมัครใจ"),
            ("3) It is not a job.", "3) ไม่ใช่อาชีพ"),
            ("4) It is not against the law.", "4) ไม่ผิดกฎหมาย"),
            ("5) It builds creativity.", "5) ส่งเสริมความคิดสร้างสรรค์"),
            ("6) It suits your age and how much money you have.", "6) เหมาะกับวัยและฐานะทางการเงิน"),
            ("7) It does not go against traditions and culture.", "7) ไม่ขัดต่อประเพณีและวัฒนธรรม"),
        ]),
        L("Learn", "Thai chess (Makruk)", "หมากรุกไทย", page="📖 p.108 to 110", lines=[
            ("Thai chess is for everyone. It trains you to observe and plan, and it helps keep the brain healthy.", "หมากรุกไทยเหมาะกับทุกคน ฝึกการสังเกตและการวางแผน และช่วยให้สมองแข็งแรง"),
            ("The board has 8 rows and 8 columns: 64 squares.", "กระดานมี 8 แถว 8 คอลัมน์ รวม 64 ช่อง"),
            ("Each side moves one piece per turn. You lose if your Khun is checkmated, or if you take more than 20 seconds for a move.", "แต่ละฝ่ายเดินได้ครั้งละ 1 ตัว จะแพ้ถ้าขุนถูกรุกจน หรือใช้เวลาเดินเกิน 20 วินาที"),
        ], table=[
            ["Piece<br>ตัวหมาก", "How it moves<br>วิธีเดิน"],
            ["Khun (king)<br>ขุน", "1 step in any direction<br>เดิน 1 ช่องได้ทุกทิศทาง"],
            ["Met<br>เม็ด", "1 step diagonally<br>เดิน 1 ช่องทแยง"],
            ["Khon<br>โคน", "1 step diagonally or 1 step forward<br>เดิน 1 ช่องทแยง หรือ 1 ช่องไปข้างหน้า"],
            ["Ma (horse)<br>ม้า", "an L-shape<br>เดินเป็นรูปตัว L"],
            ["Rua (boat)<br>เรือ", "any number of steps in a straight line, up, down or sideways<br>เดินตรงกี่ช่องก็ได้ ทั้งแนวตั้งและแนวนอน"],
            ["Bia<br>เบี้ย", "1 step forward, never back; captures diagonally; becomes a Met in the other side's zone<br>เดินหน้า 1 ช่อง ถอยไม่ได้ กินทแยง เมื่อเข้าแดนฝ่ายตรงข้ามจะกลายเป็นเม็ด"],
        ]),
        L("Learn", "Why recreation is good", "ประโยชน์ของนันทนาการ", page="📖 p.110", lines=[
            ("🙂 <b>For you</b>: less stress, more happiness; sports also make you stronger.", "🙂 ต่อตนเอง: ลดความเครียด มีความสุข กีฬายังทำให้ร่างกายแข็งแรง"),
            ("👪 <b>For your family</b>: time together, like sports, gardening or trips, makes love and warmth stronger.", "👪 ต่อครอบครัว: ใช้เวลาร่วมกัน เช่น เล่นกีฬา ทำสวน หรือไปเที่ยว ทำให้รักและอบอุ่นมากขึ้น"),
            ("🏘️ <b>For society</b>: people get along and do good things, so there are fewer problems like drugs.", "🏘️ ต่อสังคม: ผู้คนอยู่ร่วมกันอย่างสงบสุขและทำสิ่งดี ๆ ปัญหา เช่น ยาเสพติด ก็ลดลง"),
        ]),
        L("Learn", "Where can you do it?", "ทำกิจกรรมได้ที่ไหน", page="📖 p.111", lines=[
            ("At home and at school, and also in clubs, museums, cinemas, health parks, botanical gardens, forest parks, national parks and public parks.", "ที่บ้านและโรงเรียน รวมถึงชมรม พิพิธภัณฑ์ โรงภาพยนตร์ สวนสุขภาพ สวนพฤกษศาสตร์ วนอุทยาน อุทยานแห่งชาติ และสวนสาธารณะ"),
        ]),
    ],
    "words": [
        W("recreation", "นันทนาการ", "Activities you enjoy in your free time.", "กิจกรรมที่ทำอย่างสนุกในเวลาว่าง", "Gardening is my favorite recreation.", "การทำสวนเป็นนันทนาการที่ฉันชอบที่สุด", emoji="🎨"),
        W("free time", "เวลาว่าง", "Time when you don't have to work or study.", "เวลาที่ไม่ต้องทำงานหรือเรียน", "What do you do in your free time?", "เวลาว่างทำอะไร", emoji="⏰"),
        W("creativity", "ความคิดสร้างสรรค์", "Making new ideas and things.", "การคิดสิ่งใหม่ ๆ", "Drawing builds creativity.", "การวาดภาพพัฒนาความคิดสร้างสรรค์", emoji="💡"),
        W("checkmate", "รุกจน", "When the king (Khun) is attacked and cannot escape. The game is over.", "เมื่อขุนถูกรุกและหนีไม่ได้ เกมจบ", "Checkmate! I win.", "รุกจน ฉันชนะ", emoji="♟️"),
        W("Khun", "ขุน", "The most important piece in Thai chess. It moves 1 step in any direction.", "ตัวหมากที่สำคัญที่สุดในหมากรุกไทย เดินได้ 1 ช่องทุกทิศทาง", "Protect your Khun!", "ปกป้องขุนของเรา", emoji="👑"),
        W("Rua", "เรือ", "The Thai chess piece that moves any number of steps in a straight line.", "ตัวหมากรุกไทยที่เดินตรงได้หลายช่อง", "The Rua can move all the way across the board.", "เรือเดินข้ามกระดานได้", emoji="⛵"),
    ],
    "match": [
        M("Khun", "ขุน", "1 step any direction", "1 ช่องทุกทิศทาง"),
        M("Ma", "ม้า", "L-shape", "รูปตัว L"),
        M("Rua", "เรือ", "straight lines, any distance", "เดินตรงกี่ช่องก็ได้"),
        M("Met", "เม็ด", "1 step diagonally", "1 ช่องทแยง"),
        M("Bia", "เบี้ย", "forward only", "เดินหน้าอย่างเดียว"),
        M("board", "กระดาน", "64 squares", "64 ช่อง"),
    ],
    "quiz": [
        Q("A recreational activity is done…", "กิจกรรมนันทนาการทำใน…", [("in free time", "เวลาว่าง"), ("during a test", "ระหว่างสอบ"), ("as your job", "เป็นงานอาชีพ"), ("only at night", "ตอนกลางคืนเท่านั้น")],
          "Recreation is done in free time.", "นันทนาการทำในเวลาว่าง"),
        Q("Which is NOT a feature of recreation?", "ข้อใดไม่ใช่ลักษณะของนันทนาการ", [("it is against the law", "ผิดกฎหมาย"), ("people want to join", "ผู้เข้าร่วมสมัครใจ"), ("it builds creativity", "ส่งเสริมความคิดสร้างสรรค์"), ("it suits your age", "เหมาะกับวัย")],
          "Recreation must NOT be against the law, so that one is wrong.", "นันทนาการต้องไม่ผิดกฎหมาย ข้อนั้นจึงผิด"),
        Q("How many squares are on a Thai chess board?", "กระดานหมากรุกไทยมีกี่ช่อง", [("64", "64"), ("32", "32"), ("100", "100"), ("16", "16")],
          "8 rows × 8 columns = 64 squares.", "8 แถว × 8 คอลัมน์ = 64 ช่อง"),
        Q("Which piece moves in an L-shape?", "ตัวหมากใดเดินเป็นรูปตัว L", [("Ma", "ม้า"), ("Rua", "เรือ"), ("Khun", "ขุน"), ("Bia", "เบี้ย")],
          "The Ma (horse) moves in an L-shape.", "ม้าเดินเป็นรูปตัว L"),
        Q("You lose in Thai chess when…", "ในหมากรุกไทย จะแพ้เมื่อ…", [("your Khun is checkmated", "ขุนถูกรุกจน"), ("you capture a Bia", "กินเบี้ยได้"), ("you move first", "เดินก่อน"), ("you move your Ma", "เดินม้า")],
          "You lose when your Khun is checkmated.", "จะแพ้เมื่อขุนถูกรุกจน"),
        Q("Gardening with your family helps…", "การทำสวนกับครอบครัวช่วย…", [("make family love stronger", "ทำให้ครอบครัวรักกันมากขึ้น"), ("cause fights", "ทำให้ทะเลาะกัน"), ("stop growth", "หยุดการเจริญเติบโต"), ("waste time", "เสียเวลา")],
          "Doing things together helps make family love stronger.", "การทำกิจกรรมร่วมกันทำให้ครอบครัวรักกันมากขึ้น"),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 107, ("Is the activity in the picture a recreational activity? Why?", "กิจกรรมในภาพเป็นกิจกรรมนันทนาการไหม เพราะอะไร"), kind="class", classNote=TALK),
        X(("Activity 1", "กิจกรรมที่ 1"), 112, ("What type of recreational activity does the picture show? What do the people need to know to join it?", "ภาพแสดงกิจกรรมนันทนาการประเภทใด ผู้เข้าร่วมต้องมีความรู้อะไร"), kind="class", classNote=TALK),
        X(("Activity 2", "กิจกรรมที่ 2"), 112, ("Write your own recreational activity and how to do it. What are its benefits?", "เขียนกิจกรรมนันทนาการของตนเองและวิธีทำ มีประโยชน์อย่างไร"), kind="open",
          answer=("Example: Gardening. I plant vegetables and water them every evening. It relaxes me, gives me exercise and teaches me about plants.", "ตัวอย่าง: ทำสวน ฉันปลูกผักและรดน้ำทุกเย็น ทำให้ผ่อนคลาย ได้ออกกำลังกาย และได้เรียนรู้เรื่องพืช")),
    ],
}

S8, S9, S10, S11, S12 = ("Movements · Book p.78 to 81", "Rhythmic Exercise · Book p.85", "Gymnastics · Book p.96 to 99",
                         "Relay Races · Book p.102 to 105", "Recreation · Book p.108 to 111")
bank = [
    B("Pushing, pulling and kicking are…", "การผลัก ดึง และเตะ เป็น…", [("strength movements", "การเคลื่อนไหวแบบใช้แรง"), ("balancing movements", "การเคลื่อนไหวแบบทรงตัว"), ("rest activities", "กิจกรรมพักผ่อน"), ("recreation only", "นันทนาการเท่านั้น")],
      "Pushing, pulling and kicking are strength movements.", "การผลัก ดึง และเตะเป็นการเคลื่อนไหวแบบใช้แรง", S8),
    B("Walking on a beam is a…", "การเดินบนคานทรงตัวเป็น…", [("balancing movement", "การเคลื่อนไหวแบบทรงตัว"), ("strength movement", "การเคลื่อนไหวแบบใช้แรง"), ("relay race", "การวิ่งผลัด"), ("rhythmic song", "เพลงประกอบจังหวะ")],
      "Walking on a beam is a balancing movement.", "การเดินบนคานทรงตัวเป็นการเคลื่อนไหวแบบทรงตัว", S8),
    B("Running needs mainly…", "การวิ่งต้องใช้…เป็นหลัก", [("muscle endurance", "ความอดทนของกล้ามเนื้อ"), ("balance on one leg", "การทรงตัวขาเดียว"), ("flexibility only", "ความยืดหยุ่นเท่านั้น"), ("no energy", "ไม่ใช้พลังงาน")],
      "Running needs muscle endurance.", "การวิ่งต้องใช้ความอดทนของกล้ามเนื้อ", S8),
    B("FITT stands for Frequency, Intensity, Time and…", "FITT ย่อมาจาก ความบ่อย ความหนัก เวลา และ…", [("Type", "ประเภท"), ("Team", "ทีม"), ("Talk", "การพูด"), ("Test", "การทดสอบ")],
      "The last T is Type.", "ตัว T สุดท้ายคือ ประเภท", S8),
    B("Which shows the right exercise intensity?", "ข้อใดแสดงความหนักของการออกกำลังกายที่เหมาะสม", [("sweating and breathing faster", "เหงื่อออกและหายใจเร็วขึ้น"), ("feeling sleepy", "รู้สึกง่วงนอน"), ("no change at all", "ไม่มีอะไรเปลี่ยนแปลง"), ("feeling cold", "รู้สึกหนาว")],
      "Sweating and breathing faster show the right intensity.", "เหงื่อออกและหายใจเร็วขึ้นแสดงถึงความหนักที่เหมาะสม", S8),
    B("Which is a benefit of exercise for the mind?", "ข้อใดเป็นประโยชน์ของการออกกำลังกายต่อจิตใจ", [("feeling happy and cheerful", "รู้สึกมีความสุขและร่าเริง"), ("getting angry", "โกรธง่าย"), ("feeling bored", "รู้สึกเบื่อ"), ("worrying more", "กังวลมากขึ้น")],
      "Exercise means feeling happy and cheerful.", "การออกกำลังกายทำให้มีความสุขและร่าเริง", S8),
    B("Rhythmic exercise is…", "กิจกรรมเข้าจังหวะคือ…", [("moving in time with music", "การเคลื่อนไหวให้เข้ากับจังหวะเพลง"), ("sitting still", "การนั่งนิ่ง ๆ"), ("reading quietly", "การอ่านหนังสือเงียบ ๆ"), ("sleeping", "การนอนหลับ")],
      "Rhythmic exercise is moving in time with music.", "กิจกรรมเข้าจังหวะคือการเคลื่อนไหวให้เข้ากับจังหวะเพลง", S9),
    B("\"Ground Gee La\" is a song about…", "เพลงกราวกีฬาเป็นเพลงเกี่ยวกับ…", [("being a good sport", "ความมีน้ำใจนักกีฬา"), ("cooking", "การทำอาหาร"), ("the sea", "ทะเล"), ("school uniforms", "เครื่องแบบนักเรียน")],
      "It is about being a good sport.", "เป็นเพลงเกี่ยวกับความมีน้ำใจนักกีฬา", S9),
    B("Which is a safety rule for gymnastics?", "ข้อใดเป็นกฎความปลอดภัยของยิมนาสติก", [("check the mats are safe", "ตรวจดูว่าเบาะปลอดภัย"), ("practise on concrete", "ฝึกบนพื้นปูน"), ("skip the warm-up", "ไม่อบอุ่นร่างกาย"), ("play around and joke", "เล่นและหยอกล้อกัน")],
      "Check the mats and the place are safe.", "ตรวจดูว่าเบาะและสถานที่ปลอดภัย", S10),
    B("In rolling backward, your hands go…", "ในการม้วนหลัง มือวางไว้…", [("beside your ears", "ข้างหู"), ("on your knees", "บนเข่า"), ("behind your back", "ข้างหลัง"), ("in your pockets", "ในกระเป๋า")],
      "Put your hands beside your ears, palms facing back.", "วางมือข้างหู หงายฝ่ามือไปข้างหลัง", S10),
    B("Hok-Sarm-Sao is a…", "หกสามเส้าคือ…", [("headstand", "การตั้งศีรษะ"), ("relay game", "เกมผลัด"), ("song", "เพลง"), ("chess piece", "ตัวหมากรุก")],
      "Hok-Sarm-Sao is a headstand.", "หกสามเส้าคือการตั้งศีรษะ", S10),
    B("A human tower needs good balance and…", "การต่อตัวต้องใช้การทรงตัวที่ดีและ…", [("teamwork", "การทำงานเป็นทีม"), ("a ball", "ลูกบอล"), ("music", "เพลง"), ("a baton", "ไม้ผลัด")],
      "A human tower needs balance and teamwork.", "การต่อตัวต้องใช้การทรงตัวและการทำงานเป็นทีม", S10),
    B("Relay races build…", "เกมผลัดช่วยพัฒนา…", [("teamwork and planning", "การทำงานเป็นทีมและการวางแผน"), ("laziness", "ความขี้เกียจ"), ("selfishness", "ความเห็นแก่ตัว"), ("fear", "ความกลัว")],
      "Relay races build teamwork and planning.", "เกมผลัดช่วยพัฒนาการทำงานเป็นทีมและการวางแผน", S11),
    B("In zigzag dribbling, you must not…", "ในการเลี้ยงลูกซิกแซก ห้าม…", [("hit the poles", "ชนเสา"), ("move the ball", "เคลื่อนลูกบอล"), ("go back to your team", "กลับไปที่ทีม"), ("pass to the next player", "ส่งให้ผู้เล่นคนต่อไป")],
      "Do not hit the poles.", "ห้ามชนเสา", S11),
    B("Rattan ball over the net: the first side to how many points wins?", "ตะกร้อข้ามตาข่าย: ฝ่ายที่ได้กี่คะแนนก่อนชนะ", [("10", "10"), ("3", "3"), ("21", "21"), ("100", "100")],
      "The first side to 10 points wins.", "ฝ่ายที่ได้ 10 คะแนนก่อนชนะ", S11),
    B("Which is a recreational activity?", "ข้อใดเป็นกิจกรรมนันทนาการ", [("gardening in your free time", "ทำสวนในเวลาว่าง"), ("doing a test", "ทำข้อสอบ"), ("stealing", "ขโมยของ"), ("a job at a factory", "ทำงานในโรงงาน")],
      "Gardening in your free time is recreation.", "การทำสวนในเวลาว่างเป็นนันทนาการ", S12),
    B("Which Thai chess piece moves in straight lines any distance?", "ตัวหมากรุกไทยใดเดินตรงได้กี่ช่องก็ได้", [("Rua", "เรือ"), ("Met", "เม็ด"), ("Khun", "ขุน"), ("Bia", "เบี้ย")],
      "The Rua (boat) moves in straight lines any distance.", "เรือเดินตรงได้กี่ช่องก็ได้", S12),
    B("A Bia that reaches the other side's zone becomes a…", "เบี้ยที่เข้าแดนฝ่ายตรงข้ามจะกลายเป็น…", [("Met", "เม็ด"), ("Khun", "ขุน"), ("Rua", "เรือ"), ("Ma", "ม้า")],
      "It is promoted to a Met.", "จะกลายเป็นเม็ด", S12),
    B("How does recreation help society?", "นันทนาการช่วยสังคมอย่างไร", [("people get along and there are fewer problems", "ผู้คนอยู่ร่วมกันได้ดีและปัญหาลดลง"), ("more crime", "อาชญากรรมเพิ่มขึ้น"), ("more drugs", "ยาเสพติดเพิ่มขึ้น"), ("more fights", "การทะเลาะเพิ่มขึ้น")],
      "People get along and there are fewer problems like drugs.", "ผู้คนอยู่ร่วมกันได้ดี และปัญหา เช่น ยาเสพติด ลดลง", S12),
    B("Which is a good place for recreation?", "ข้อใดเป็นสถานที่ที่เหมาะกับนันทนาการ", [("a public park", "สวนสาธารณะ"), ("a busy road", "ถนนที่รถพลุกพล่าน"), ("a construction site", "สถานที่ก่อสร้าง"), ("a factory", "โรงงาน")],
      "A public park is a good place for recreation.", "สวนสาธารณะเป็นสถานที่ที่เหมาะกับนันทนาการ", S12),
]

for en, th in {"Chapter 8: Physical Movements": "บทที่ 8: การเคลื่อนไหวร่างกาย", "Movements": "การเคลื่อนไหว",
               "Chapter 9: Rhythmic Exercises": "บทที่ 9: กิจกรรมเข้าจังหวะ", "Rhythmic Exercise": "กิจกรรมเข้าจังหวะ",
               "Chapter 10: Basic Flexibility Exercises": "บทที่ 10: กายบริหารแบบยืดหยุ่นพื้นฐาน", "Gymnastics": "ยิมนาสติก",
               "Chapter 11: Having Fun with Relay Races": "บทที่ 11: สนุกกับเกมผลัด", "Relay Races": "เกมผลัด",
               "Chapter 12: Recreational Activities": "บทที่ 12: กิจกรรมนันทนาการ", "Recreation": "นันทนาการ",
               "Physical Activities": "กิจกรรมทางกาย"}.items():
    T(en, th)

build(U, "Physical Activities", "Book p.76 to 112", [ch8, ch9, ch10, ch11, ch12], bank)
