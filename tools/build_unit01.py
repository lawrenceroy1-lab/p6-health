"""Builds Unit 1 (Ourselves: Chapter 1 Body Systems) for the P.6 Health and PE website.

Run:  python3 tools/build_unit01.py

Source: Super Work-Textbook Health and Physical Education P.6 (answer key edition), book pages 1 to 17.
All teaching text is written in our own simple words (no copying of book pages).
Book Activities answers marked key=True come from the answer key edition.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from kit import B, L, M, Q, W, X, build, sort  # noqa: E402

U = "01"
IMG = "img/unit01/"

TALK = ("Talk about this with your class and T. Roy.", "คุยเรื่องนี้กับเพื่อนในห้องและครูรอย")

# ------------------------------------------------------------------ 1. START
opener = {
    "id": "start", "title": "Chapter 1: Body Systems", "short": "Start", "pages": "Book p.1 to 3",
    "learn": [
        L("Welcome", "Welcome to Unit 1: Ourselves!", "ยินดีต้อนรับสู่หน่วยที่ 1: ตัวเรา", page="📖 p.1", img=IMG + "body-systems.svg", lines=[
            ("In this unit you will learn how your body works.", "ในหน่วยนี้นักเรียนจะได้เรียนรู้ว่าร่างกายของเราทำงานอย่างไร"),
            ("🫁 the <b>respiratory system</b>: how we breathe", "🫁 ระบบหายใจ: เราหายใจอย่างไร"),
            ("🫀 the <b>circulatory system</b>: the heart and the blood", "🫀 ระบบไหลเวียนเลือด: หัวใจและเลือด"),
            ("🌱 the <b>reproductive system</b>: how our bodies grow up", "🌱 ระบบสืบพันธุ์: ร่างกายของเราเจริญเติบโตอย่างไร"),
            ("You will also learn how to take care of each system.", "นักเรียนจะได้เรียนวิธีดูแลแต่ละระบบด้วย"),
        ]),
        L("Learn", "What is a body system?", "ระบบร่างกายคืออะไร", page="📖 p.2", lines=[
            ("An <b>organ</b> is a body part with a special job. The heart and the lungs are organs.", "อวัยวะ คือส่วนของร่างกายที่มีหน้าที่พิเศษ หัวใจและปอดเป็นอวัยวะ"),
            ("A <b>body system</b> is a group of organs that work together.", "ระบบร่างกาย คือกลุ่มของอวัยวะที่ทำงานร่วมกัน"),
            ("Our body has many systems, and they also help each other.", "ร่างกายของเรามีหลายระบบ และแต่ละระบบก็ช่วยเหลือกัน"),
            ("When all the systems work well, we can grow and develop as we get older.", "เมื่อทุกระบบทำงานได้ดี เราก็เจริญเติบโตและพัฒนาได้ตามวัย"),
        ], note=("Think of a football team: each player has a job, but they win by working together.", "ลองนึกถึงทีมฟุตบอล ผู้เล่นแต่ละคนมีหน้าที่ของตัวเอง แต่จะชนะได้ต้องทำงานร่วมกัน")),
        L("Look", "Organs inside the body", "อวัยวะภายในร่างกาย", page="📖 p.3", lines=[
            ("Open your book to page 3 and look at the big picture of the body.", "เปิดหนังสือหน้า 3 แล้วดูภาพร่างกายภาพใหญ่"),
            ("You can see the <b>liver</b>, the <b>stomach</b>, the <b>small intestine</b> and the <b>colon</b>. They help us digest food.", "นักเรียนจะเห็นตับ กระเพาะอาหาร ลำไส้เล็ก และลำไส้ใหญ่ อวัยวะเหล่านี้ช่วยย่อยอาหาร"),
            ("In this chapter we study 3 body systems: respiratory, circulatory and reproductive.", "ในบทนี้เราจะเรียน 3 ระบบ คือ ระบบหายใจ ระบบไหลเวียนเลือด และระบบสืบพันธุ์"),
        ], note=("Why do we need fresh air to live? You will find out in the next lesson!", "ทำไมเราต้องหายใจเอาอากาศบริสุทธิ์เข้าไปจึงจะมีชีวิตอยู่ได้ หาคำตอบได้ในบทเรียนถัดไป")),
    ],
    "book": [
        X(("Let's Get Started!", "มาเริ่มกันเลย"), 2,
          ("From the picture, what are the organs? Which body system do they belong to?", "จากภาพ มีอวัยวะอะไรบ้าง และอวัยวะเหล่านั้นอยู่ในระบบใดของร่างกาย"),
          kind="class", classNote=TALK),
        X(("Look at the picture: Question 1", "ดูภาพ: ข้อ 1"), 3,
          ("From the picture, what organs are Nos. 1 and 2? What are their functions?", "จากภาพ อวัยวะหมายเลข 1 และ 2 คืออะไร และมีหน้าที่อะไร"),
          answer=("No. 1 is a lung. It takes in oxygen and gets rid of carbon dioxide. No. 2 is the heart. It pumps blood to every part of the body.",
                  "หมายเลข 1 คือปอด ทำหน้าที่รับออกซิเจนเข้าและกำจัดคาร์บอนไดออกไซด์ออก หมายเลข 2 คือหัวใจ ทำหน้าที่สูบฉีดเลือดไปทุกส่วนของร่างกาย"),
          hint=("No. 1 is pink and spongy, one on each side of the chest. No. 2 is in the middle, a little to the left.", "หมายเลข 1 สีชมพู นุ่มเหมือนฟองน้ำ มีข้างละหนึ่งในหน้าอก หมายเลข 2 อยู่ตรงกลางค่อนไปทางซ้าย")),
    ],
}

# ------------------------------------------------------------------ 2. BREATHING
resp_words = [
    W("nose", "จมูก", "The way air comes into the body. It also cleans dust out of the air.", "ทางที่อากาศเข้าสู่ร่างกาย และยังกรองฝุ่นออกจากอากาศด้วย",
      "Breathe in through your nose.", "หายใจเข้าทางจมูก", emoji="👃"),
    W("trachea", "หลอดลม", "A long tube that takes air from the throat down to the lungs. It is also called the windpipe.", "ท่อยาวที่นำอากาศจากลำคอลงไปสู่ปอด",
      "Air goes down the trachea to the lungs.", "อากาศลงไปตามหลอดลมสู่ปอด", emoji="🌬️"),
    W("lungs", "ปอด", "Two soft, spongy organs in the chest. They take oxygen into the blood and take carbon dioxide out.", "อวัยวะนุ่มคล้ายฟองน้ำ 2 ข้างในหน้าอก นำออกซิเจนเข้าสู่เลือดและนำคาร์บอนไดออกไซด์ออก",
      "We have two lungs, one on each side of the chest.", "เรามีปอด 2 ข้าง อยู่ข้างละหนึ่งในหน้าอก", emoji="🫁"),
    W("alveoli", "ถุงลม", "Tiny air sacs inside the lungs. Oxygen and carbon dioxide swap places here. One sac is an alveolus.", "ถุงลมเล็ก ๆ ในปอด เป็นที่แลกเปลี่ยนออกซิเจนกับคาร์บอนไดออกไซด์",
      "The alveoli look like tiny bunches of grapes.", "ถุงลมมีลักษณะเหมือนพวงองุ่นเล็ก ๆ", emoji="🍇"),
    W("diaphragm", "กะบังลม", "A big flat muscle under the lungs. It moves down when we breathe in and up when we breathe out.", "กล้ามเนื้อแผ่นใหญ่ใต้ปอด เลื่อนลงเมื่อหายใจเข้าและเลื่อนขึ้นเมื่อหายใจออก",
      "Put your hand on your tummy and feel your diaphragm move.", "วางมือบนท้องแล้วรู้สึกถึงกะบังลมที่ขยับ", emoji="〰️"),
    W("ribs", "กระดูกซี่โครง", "The bones around the chest. They protect the lungs and move up and out when we breathe in.", "กระดูกรอบหน้าอก ปกป้องปอด และยกขึ้นและออกเมื่อหายใจเข้า",
      "Your ribs move up and out when you breathe in.", "ซี่โครงยกขึ้นและออกเมื่อหายใจเข้า", emoji="🦴"),
    W("oxygen", "ออกซิเจน", "A gas in the air. Every cell in our body needs it to live.", "แก๊สในอากาศ ทุกเซลล์ในร่างกายต้องใช้เพื่อมีชีวิตอยู่",
      "Fresh air has lots of oxygen.", "อากาศบริสุทธิ์มีออกซิเจนมาก", emoji="🟢"),
    W("carbon dioxide", "คาร์บอนไดออกไซด์", "A waste gas made by our body. We breathe it out.", "แก๊สของเสียที่ร่างกายสร้างขึ้น เราหายใจมันออกไป",
      "We breathe out carbon dioxide.", "เราหายใจเอาคาร์บอนไดออกไซด์ออก", emoji="💨"),
    W("inhale", "หายใจเข้า", "To breathe in.", "หายใจเอาอากาศเข้า", "Inhale slowly through your nose.", "หายใจเข้าช้า ๆ ทางจมูก", pos="verb", emoji="⬇️"),
    W("exhale", "หายใจออก", "To breathe out.", "หายใจเอาอากาศออก", "Exhale slowly through your mouth.", "หายใจออกช้า ๆ ทางปาก", pos="verb", emoji="⬆️"),
]

breathing = {
    "id": "resp", "title": "Respiratory System", "short": "Breathing", "pages": "Book p.4 to 6",
    "learn": [
        L("Learn", "What is the respiratory system?", "ระบบหายใจคืออะไร", page="📖 p.4", lines=[
            ("<b>Respiration</b> means taking air into the body and pushing it out again.", "การหายใจ คือการนำอากาศเข้าสู่ร่างกายและดันออกมา"),
            ("When we breathe in, we take in <b>oxygen</b>. The blood carries it to every cell.", "เมื่อหายใจเข้า เรารับออกซิเจนเข้ามา เลือดจะนำไปส่งทุกเซลล์"),
            ("When we breathe out, we get rid of <b>carbon dioxide</b>, a waste gas.", "เมื่อหายใจออก เรากำจัดคาร์บอนไดออกไซด์ซึ่งเป็นแก๊สของเสียออกไป"),
            ("Without oxygen, the other body systems cannot work. It also helps the body grow.", "ถ้าไม่มีออกซิเจน ระบบอื่น ๆ ของร่างกายจะทำงานไม่ได้ ออกซิเจนยังช่วยให้ร่างกายเจริญเติบโตด้วย"),
        ]),
        L("Learn", "The 4 main organs", "อวัยวะสำคัญ 4 อย่าง", page="📖 p.4", img=IMG + "breathing-organs.svg", lines=[
            ("👃 <b>Nose</b>: lets air in and cleans out dust.", "👃 จมูก: ให้อากาศเข้าและกรองฝุ่น"),
            ("🌬️ <b>Trachea</b> (windpipe): a long tube that takes air down to the lungs.", "🌬️ หลอดลม: ท่อยาวนำอากาศลงไปสู่ปอด"),
            ("🫁 <b>Lungs</b>: two spongy organs, one on each side of the chest. They swap the gases.", "🫁 ปอด: อวัยวะคล้ายฟองน้ำ 2 ข้างในหน้าอก ทำหน้าที่แลกเปลี่ยนแก๊ส"),
            ("🍇 <b>Alveoli</b>: millions of tiny air sacs inside the lungs, where oxygen goes into the blood.", "🍇 ถุงลม: ถุงลมเล็ก ๆ จำนวนมากในปอด เป็นที่ที่ออกซิเจนเข้าสู่เลือด"),
        ]),
        L("Learn", "Breathing in and breathing out", "การหายใจเข้าและหายใจออก", page="📖 p.5", img=IMG + "breathe-in-out.svg", table=[
            ["", "⬇️ Breathing in (inhale)<br>หายใจเข้า", "⬆️ Breathing out (exhale)<br>หายใจออก"],
            ["Air<br>อากาศ", "comes in through the nose<br>เข้าทางจมูก", "goes out<br>ออกไป"],
            ["Ribs<br>ซี่โครง", "move up and out<br>ยกขึ้นและออก", "move down and in<br>ลดลงและเข้า"],
            ["Diaphragm<br>กะบังลม", "contracts and moves down<br>หดตัวและเลื่อนลง", "relaxes and moves up<br>คลายตัวและเลื่อนขึ้น"],
            ["Lungs<br>ปอด", "expand (get bigger)<br>ขยายตัว", "contract (get smaller)<br>หดตัว"],
        ], note=("Try it! Put your hands on your ribs and take a deep breath. Can you feel them move up and out?", "ลองดู วางมือบนซี่โครงแล้วหายใจเข้าลึก ๆ รู้สึกไหมว่าซี่โครงยกขึ้นและออก")),
        L("Learn", "Swapping gases in the alveoli", "การแลกเปลี่ยนแก๊สในถุงลม", page="📖 p.5", lines=[
            ("Breathing in: oxygen moves from the alveoli into the blood. The blood takes it to all the cells.", "หายใจเข้า: ออกซิเจนเคลื่อนจากถุงลมเข้าสู่เลือด แล้วเลือดนำไปส่งทุกเซลล์"),
            ("At the same time, carbon dioxide moves from the blood into the alveoli.", "ในเวลาเดียวกัน คาร์บอนไดออกไซด์เคลื่อนจากเลือดเข้าสู่ถุงลม"),
            ("Breathing out: the carbon dioxide leaves the lungs and goes out of the body.", "หายใจออก: คาร์บอนไดออกไซด์ออกจากปอดและออกจากร่างกาย"),
        ], examples=[("Oxygen IN, carbon dioxide OUT.", "ออกซิเจนเข้า คาร์บอนไดออกไซด์ออก")]),
        L("Care", "Taking care of the respiratory system", "การดูแลระบบหายใจ", page="📖 p.6", lines=[
            ("1) Stay in places with clean air. Clean air has more oxygen.", "1) อยู่ในที่ที่มีอากาศบริสุทธิ์ เพราะมีออกซิเจนมากกว่า"),
            ("2) Keep your body warm, especially when the weather changes.", "2) รักษาร่างกายให้อบอุ่น โดยเฉพาะเมื่ออากาศเปลี่ยนแปลง"),
            ("3) Do not smoke, and stay away from cigarette smoke. It can cause lung diseases such as emphysema and lung cancer.", "3) ไม่สูบบุหรี่และอยู่ห่างจากควันบุหรี่ เพราะทำให้เกิดโรคปอด เช่น ถุงลมโป่งพองและมะเร็งปอด"),
            ("4) Do not wear clothes that are too tight. The lungs cannot open fully.", "4) ไม่สวมเสื้อผ้าที่รัดแน่นเกินไป เพราะปอดขยายได้ไม่เต็มที่"),
            ("5) Exercise often, so your lungs get stronger.", "5) ออกกำลังกายสม่ำเสมอ ปอดจะแข็งแรงขึ้น"),
            ("6) Stay away from people with breathing illnesses, such as a cold or tuberculosis (TB).", "6) อยู่ห่างจากผู้ป่วยโรคทางเดินหายใจ เช่น ไข้หวัดหรือวัณโรค"),
        ]),
    ],
    "words": resp_words,
    "match": [
        M("nose", "จมูก", "cleans dust out of the air", "กรองฝุ่นออกจากอากาศ"),
        M("trachea", "หลอดลม", "tube from the throat to the lungs", "ท่อจากลำคอไปสู่ปอด"),
        M("lungs", "ปอด", "swap oxygen and carbon dioxide", "แลกเปลี่ยนออกซิเจนกับคาร์บอนไดออกไซด์"),
        M("alveoli", "ถุงลม", "tiny air sacs", "ถุงลมเล็ก ๆ"),
        M("diaphragm", "กะบังลม", "muscle under the lungs", "กล้ามเนื้อใต้ปอด"),
        M("inhale", "หายใจเข้า", "breathe in", "หายใจเอาอากาศเข้า"),
        M("exhale", "หายใจออก", "breathe out", "หายใจเอาอากาศออก"),
    ],
    "sort": sort(("Good or bad for your lungs?", "ดีหรือไม่ดีต่อปอด"),
                 [("👍 Good for my lungs", "ดีต่อปอด"), ("👎 Bad for my lungs", "ไม่ดีต่อปอด")], [
        ("Playing football in the park", "เล่นฟุตบอลในสวนสาธารณะ", 0, "Exercise makes your lungs stronger.", "การออกกำลังกายทำให้ปอดแข็งแรง"),
        ("Smoking a cigarette", "สูบบุหรี่", 1, "Smoke can cause lung cancer.", "ควันบุหรี่ทำให้เกิดมะเร็งปอดได้"),
        ("Sitting near people who smoke", "นั่งใกล้คนที่สูบบุหรี่", 1, "Other people's smoke hurts your lungs too.", "ควันบุหรี่จากคนอื่นก็ทำร้ายปอดของเราได้"),
        ("Walking in a forest with fresh air", "เดินในป่าที่มีอากาศบริสุทธิ์", 0, "Clean air has more oxygen.", "อากาศบริสุทธิ์มีออกซิเจนมากกว่า"),
        ("Wearing a very tight belt and shirt", "ใส่เข็มขัดและเสื้อที่รัดแน่นมาก", 1, "Tight clothes stop the lungs opening fully.", "เสื้อผ้ารัดแน่นทำให้ปอดขยายได้ไม่เต็มที่"),
        ("Wearing a jacket when it gets cold", "ใส่เสื้อแจ็กเก็ตเมื่ออากาศเย็นลง", 0, "Keep your body warm when the weather changes.", "รักษาร่างกายให้อบอุ่นเมื่ออากาศเปลี่ยน"),
        ("Hugging a friend who has a bad cough", "กอดเพื่อนที่ไอหนัก", 1, "Stay away from people with breathing illnesses.", "อยู่ห่างจากผู้ป่วยโรคทางเดินหายใจ"),
        ("Swimming every week", "ว่ายน้ำทุกสัปดาห์", 0, "Regular exercise makes your lungs stronger.", "การออกกำลังกายสม่ำเสมอทำให้ปอดแข็งแรง"),
    ]),
    "quiz": [
        Q("Which gas do we need to breathe in?", "เราต้องหายใจเอาแก๊สใดเข้าไป", [("oxygen", "ออกซิเจน"), ("carbon dioxide", "คาร์บอนไดออกไซด์"), ("smoke", "ควัน"), ("dust", "ฝุ่น")],
          "We breathe in oxygen. Every cell needs it.", "เราหายใจเอาออกซิเจนเข้า ทุกเซลล์ต้องใช้"),
        Q("Which gas do we breathe out?", "เราหายใจเอาแก๊สใดออกมา", [("carbon dioxide", "คาร์บอนไดออกไซด์"), ("oxygen", "ออกซิเจน"), ("water", "น้ำ"), ("blood", "เลือด")],
          "We breathe out carbon dioxide, a waste gas.", "เราหายใจเอาคาร์บอนไดออกไซด์ซึ่งเป็นแก๊สของเสียออกมา"),
        Q("Which organ cleans dust out of the air?", "อวัยวะใดกรองฝุ่นออกจากอากาศ", [("nose", "จมูก"), ("heart", "หัวใจ"), ("stomach", "กระเพาะอาหาร"), ("diaphragm", "กะบังลม")],
          "The nose lets air in and cleans out dust.", "จมูกให้อากาศเข้าและกรองฝุ่น"),
        Q("What is the long tube that takes air down to the lungs?", "ท่อยาวที่นำอากาศลงไปสู่ปอดคืออะไร", [("trachea", "หลอดลม"), ("artery", "หลอดเลือดแดง"), ("vein", "หลอดเลือดดำ"), ("colon", "ลำไส้ใหญ่")],
          "The trachea (windpipe) takes air from the throat to the lungs.", "หลอดลมนำอากาศจากลำคอไปสู่ปอด"),
        Q("Where do oxygen and carbon dioxide swap places?", "ออกซิเจนกับคาร์บอนไดออกไซด์แลกเปลี่ยนกันที่ใด", [("alveoli", "ถุงลม"), ("nose", "จมูก"), ("ribs", "ซี่โครง"), ("stomach", "กระเพาะอาหาร")],
          "The gases swap in the alveoli, the tiny air sacs in the lungs.", "แก๊สแลกเปลี่ยนกันที่ถุงลม ซึ่งเป็นถุงเล็ก ๆ ในปอด"),
        Q("When we breathe in, the diaphragm…", "เมื่อหายใจเข้า กะบังลม…", [("moves down", "เลื่อนลง"), ("moves up", "เลื่อนขึ้น"), ("stops", "หยุดทำงาน"), ("gets longer", "ยาวขึ้น")],
          "Breathing in: the diaphragm contracts and moves down.", "หายใจเข้า: กะบังลมหดตัวและเลื่อนลง"),
        Q("When we breathe out, the lungs…", "เมื่อหายใจออก ปอด…", [("get smaller", "เล็กลง"), ("get bigger", "ใหญ่ขึ้น"), ("move down", "เลื่อนลง"), ("fill with food", "เต็มไปด้วยอาหาร")],
          "Breathing out: the lungs contract and get smaller.", "หายใจออก: ปอดหดตัวและเล็กลง"),
        Q("How many lungs do we have?", "เรามีปอดกี่ข้าง", [("2", "2"), ("1", "1"), ("3", "3"), ("4", "4")],
          "We have 2 lungs, one on each side of the chest.", "เรามีปอด 2 ข้าง อยู่ข้างละหนึ่งในหน้าอก"),
        Q("Which is the BEST way to keep your lungs healthy?", "ข้อใดเป็นวิธีที่ดีที่สุดในการดูแลปอด", [("exercise often", "ออกกำลังกายสม่ำเสมอ"), ("wear tight clothes", "ใส่เสื้อผ้ารัดแน่น"), ("sit near smokers", "นั่งใกล้คนสูบบุหรี่"), ("stay in dusty rooms", "อยู่ในห้องที่มีฝุ่นมาก")],
          "Exercise often: it makes the lungs stronger.", "ออกกำลังกายสม่ำเสมอ ทำให้ปอดแข็งแรง"),
        Q("Smoking can cause which disease?", "การสูบบุหรี่ทำให้เกิดโรคใด", [("lung cancer", "มะเร็งปอด"), ("a broken arm", "แขนหัก"), ("tooth decay only", "ฟันผุเท่านั้น"), ("short sight", "สายตาสั้น")],
          "Smoking can cause lung cancer and emphysema.", "การสูบบุหรี่ทำให้เกิดมะเร็งปอดและถุงลมโป่งพองได้"),
    ],
}

# ------------------------------------------------------------------ 3. HEART AND BLOOD
circ_words = [
    W("heart", "หัวใจ", "A strong muscle that pumps blood around the body.", "กล้ามเนื้อแข็งแรงที่สูบฉีดเลือดไปทั่วร่างกาย",
      "Your heart beats faster when you run.", "หัวใจเต้นเร็วขึ้นเมื่อเราวิ่ง", emoji="🫀"),
    W("atrium", "ห้องบนของหัวใจ", "One of the two top rooms of the heart. They receive blood. Two of them are called atria.", "ห้องด้านบนของหัวใจ มี 2 ห้อง ทำหน้าที่รับเลือด",
      "The left atrium receives blood from the lungs.", "ห้องบนซ้ายรับเลือดจากปอด", emoji="⬆️"),
    W("ventricle", "ห้องล่างของหัวใจ", "One of the two bottom rooms of the heart. They pump blood out.", "ห้องด้านล่างของหัวใจ มี 2 ห้อง ทำหน้าที่สูบฉีดเลือดออกไป",
      "The left ventricle pumps blood to the body.", "ห้องล่างซ้ายสูบฉีดเลือดไปเลี้ยงร่างกาย", emoji="⬇️"),
    W("artery", "หลอดเลือดแดง", "A blood vessel that carries blood AWAY from the heart.", "หลอดเลือดที่นำเลือดออกจากหัวใจ",
      "Arteries carry oxygen-rich blood to the body.", "หลอดเลือดแดงนำเลือดที่มีออกซิเจนมากไปเลี้ยงร่างกาย", emoji="🔴"),
    W("vein", "หลอดเลือดดำ", "A blood vessel that carries blood BACK to the heart.", "หลอดเลือดที่นำเลือดกลับสู่หัวใจ",
      "Veins bring used blood back to the heart.", "หลอดเลือดดำนำเลือดที่ใช้แล้วกลับสู่หัวใจ", emoji="🔵"),
    W("capillary", "หลอดเลือดฝอย", "A very tiny blood vessel. It reaches every part of the body.", "หลอดเลือดขนาดเล็กมาก ไปถึงทุกส่วนของร่างกาย",
      "Capillaries are thinner than a hair.", "หลอดเลือดฝอยเล็กกว่าเส้นผม", emoji="🧵"),
    W("red blood cell", "เซลล์เม็ดเลือดแดง", "A small, round, flat blood cell that carries oxygen and nutrients.", "เซลล์เลือดกลมแบน ขนาดเล็ก นำออกซิเจนและสารอาหาร",
      "Red blood cells carry oxygen to our muscles.", "เซลล์เม็ดเลือดแดงนำออกซิเจนไปสู่กล้ามเนื้อ", emoji="🔴"),
    W("white blood cell", "เซลล์เม็ดเลือดขาว", "A bigger blood cell that fights germs.", "เซลล์เลือดที่ใหญ่กว่า ทำหน้าที่ต่อสู้กับเชื้อโรค",
      "White blood cells help us get better when we are sick.", "เซลล์เม็ดเลือดขาวช่วยให้เราหายป่วย", emoji="🛡️"),
    W("platelets", "เกล็ดเลือด", "Tiny pieces in the blood that make it clot, so bleeding stops.", "ชิ้นเล็ก ๆ ในเลือด ทำให้เลือดแข็งตัวเพื่อหยุดเลือด",
      "Platelets stop the bleeding when you cut your finger.", "เกล็ดเลือดช่วยหยุดเลือดเมื่อนิ้วถูกบาด", emoji="🩹"),
    W("nutrients", "สารอาหาร", "The good things in food that help the body grow and stay healthy.", "สิ่งที่มีประโยชน์ในอาหาร ช่วยให้ร่างกายเติบโตและแข็งแรง",
      "The blood carries nutrients to every cell.", "เลือดนำสารอาหารไปสู่ทุกเซลล์", emoji="🍎"),
]

heart = {
    "id": "circ", "title": "Circulatory System", "short": "Heart and Blood", "pages": "Book p.7 to 10",
    "learn": [
        L("Learn", "What is the circulatory system?", "ระบบไหลเวียนเลือดคืออะไร", page="📖 p.7", lines=[
            ("Every part of the body needs <b>oxygen</b> and <b>nutrients</b> all the time.", "ทุกส่วนของร่างกายต้องการออกซิเจนและสารอาหารตลอดเวลา"),
            ("The body also makes waste, like carbon dioxide, that must be taken away.", "ร่างกายยังสร้างของเสีย เช่น คาร์บอนไดออกไซด์ ที่ต้องถูกนำออกไป"),
            ("The circulatory system moves oxygen, nutrients and waste around the body.", "ระบบไหลเวียนเลือดทำหน้าที่ลำเลียงออกซิเจน สารอาหาร และของเสียไปทั่วร่างกาย"),
            ("It has 3 main parts: the <b>heart</b>, the <b>blood vessels</b> and the <b>blood</b>.", "มีส่วนสำคัญ 3 ส่วน คือ หัวใจ หลอดเลือด และเลือด"),
        ]),
        L("Learn", "The heart has 4 rooms", "หัวใจมี 4 ห้อง", page="📖 p.7", img=IMG + "heart-chambers.svg", lines=[
            ("The heart is a strong muscle. When it squeezes, it pushes blood out.", "หัวใจเป็นกล้ามเนื้อที่แข็งแรง เมื่อบีบตัวจะดันเลือดออกไป"),
            ("The rooms are called <b>chambers</b>. The 2 top ones are <b>atria</b>, the 2 bottom ones are <b>ventricles</b>.", "ห้องของหัวใจเรียกว่า ห้องหัวใจ ห้องบน 2 ห้องเรียกว่า เอเทรียม ห้องล่าง 2 ห้องเรียกว่า เวนทริเคิล"),
        ], table=[
            ["Chamber<br>ห้องหัวใจ", "Its job<br>หน้าที่"],
            ["Right atrium<br>ห้องบนขวา", "receives used blood (rich in carbon dioxide) from the body, then passes it to the right ventricle<br>รับเลือดที่ใช้แล้วจากร่างกาย แล้วส่งต่อไปห้องล่างขวา"],
            ["Right ventricle<br>ห้องล่างขวา", "pumps that blood to the lungs to pick up oxygen<br>สูบฉีดเลือดไปที่ปอดเพื่อรับออกซิเจน"],
            ["Left atrium<br>ห้องบนซ้าย", "receives oxygen-rich blood from the lungs, then passes it to the left ventricle<br>รับเลือดที่มีออกซิเจนมากจากปอด แล้วส่งต่อไปห้องล่างซ้าย"],
            ["Left ventricle<br>ห้องล่างซ้าย", "pumps blood to every part of the body, except the lungs<br>สูบฉีดเลือดไปเลี้ยงทุกส่วนของร่างกาย ยกเว้นปอด"],
        ]),
        L("Learn", "3 kinds of blood vessels", "หลอดเลือด 3 ชนิด", page="📖 p.8", img=IMG + "blood-vessels.svg", lines=[
            ("Blood vessels are tubes that reach every part of the body.", "หลอดเลือดเป็นท่อที่ไปถึงทุกส่วนของร่างกาย"),
            ("🔴 <b>Arteries</b> carry oxygen-rich blood FROM the heart to the body.", "🔴 หลอดเลือดแดง นำเลือดที่มีออกซิเจนมากจากหัวใจไปสู่ร่างกาย"),
            ("🔵 <b>Veins</b> carry used blood (rich in carbon dioxide) BACK to the heart.", "🔵 หลอดเลือดดำ นำเลือดที่ใช้แล้วกลับสู่หัวใจ"),
            ("🧵 <b>Capillaries</b> are very tiny. They join the arteries to the veins and reach every cell.", "🧵 หลอดเลือดฝอย มีขนาดเล็กมาก เชื่อมหลอดเลือดแดงกับหลอดเลือดดำ และไปถึงทุกเซลล์"),
        ], note=("Memory trick: <b>A</b>rteries go <b>A</b>way from the heart.", "เคล็ดลับช่วยจำ: Arteries (หลอดเลือดแดง) ไป Away (ออกจาก) หัวใจ")),
        L("Learn", "What is in our blood?", "ในเลือดมีอะไรบ้าง", page="📖 p.8", img=IMG + "blood-cells.svg", lines=[
            ("Blood is a liquid that carries nutrients and oxygen to every part of the body.", "เลือดเป็นของเหลวที่นำสารอาหารและออกซิเจนไปสู่ทุกส่วนของร่างกาย"),
            ("🔴 <b>Red blood cells</b>: the most common cells. Small, round and flat. They carry oxygen and nutrients.", "🔴 เซลล์เม็ดเลือดแดง: มีจำนวนมากที่สุด เล็ก กลม แบน นำออกซิเจนและสารอาหาร"),
            ("🛡️ <b>White blood cells</b>: bigger than red cells. They fight germs.", "🛡️ เซลล์เม็ดเลือดขาว: ใหญ่กว่าเม็ดเลือดแดง ต่อสู้กับเชื้อโรค"),
            ("🩹 <b>Platelets</b>: tiny pieces that make the blood clot, so a cut stops bleeding.", "🩹 เกล็ดเลือด: ชิ้นเล็ก ๆ ที่ทำให้เลือดแข็งตัว แผลจึงหยุดเลือด"),
        ]),
        L("Learn", "The journey of the blood", "การเดินทางของเลือด", page="📖 p.9", img=IMG + "blood-path.svg", lines=[
            ("1) Veins bring used blood from the body to the <b>right atrium</b>.", "1) หลอดเลือดดำนำเลือดที่ใช้แล้วจากร่างกายมาสู่ห้องบนขวา"),
            ("2) The right atrium squeezes the blood into the <b>right ventricle</b>.", "2) ห้องบนขวาบีบตัวส่งเลือดลงไปห้องล่างขวา"),
            ("3) The right ventricle pumps the blood to the <b>lungs</b>.", "3) ห้องล่างขวาสูบฉีดเลือดไปที่ปอด"),
            ("4) In the lungs, the blood drops carbon dioxide and picks up oxygen. It goes to the <b>left atrium</b>.", "4) ที่ปอด เลือดปล่อยคาร์บอนไดออกไซด์และรับออกซิเจน แล้วไปที่ห้องบนซ้าย"),
            ("5) The left atrium squeezes the blood into the <b>left ventricle</b>.", "5) ห้องบนซ้ายบีบตัวส่งเลือดลงไปห้องล่างซ้าย"),
            ("6) The left ventricle pumps the blood out through the main artery to the whole body.", "6) ห้องล่างซ้ายสูบฉีดเลือดออกทางหลอดเลือดแดงใหญ่ไปเลี้ยงทั้งร่างกาย"),
        ], note=("The right side of the heart sends blood to the lungs. The left side sends blood to the body.", "หัวใจซีกขวาส่งเลือดไปปอด หัวใจซีกซ้ายส่งเลือดไปเลี้ยงร่างกาย")),
        L("Care", "Taking care of the circulatory system", "การดูแลระบบไหลเวียนเลือด", page="📖 p.10", lines=[
            ("1) Eat healthy food such as meat, liver and egg yolk. Do not eat too much fatty food.", "1) กินอาหารที่มีประโยชน์ เช่น เนื้อสัตว์ ตับ ไข่แดง ไม่กินอาหารที่มีไขมันมากเกินไป"),
            ("2) Drink 2 liters of water every day. Water is the main part of blood.", "2) ดื่มน้ำวันละ 2 ลิตร เพราะน้ำเป็นส่วนประกอบหลักของเลือด"),
            ("3) Exercise often to keep your heart muscle strong.", "3) ออกกำลังกายสม่ำเสมอเพื่อให้กล้ามเนื้อหัวใจแข็งแรง"),
            ("4) Sleep at least 6 to 8 hours a day.", "4) นอนหลับวันละอย่างน้อย 6 ถึง 8 ชั่วโมง"),
            ("5) Keep yourself happy and cheerful.", "5) ทำจิตใจให้ร่าเริงแจ่มใส"),
            ("6) Avoid rough play that could hurt you and make you bleed.", "6) หลีกเลี่ยงการเล่นรุนแรงที่อาจทำให้บาดเจ็บและเลือดออก"),
            ("7) Get a health check-up with a doctor every year.", "7) ตรวจสุขภาพกับแพทย์ทุกปี"),
        ]),
    ],
    "words": circ_words,
    "match": [
        M("heart", "หัวใจ", "pumps blood", "สูบฉีดเลือด"),
        M("artery", "หลอดเลือดแดง", "away from the heart", "ออกจากหัวใจ"),
        M("vein", "หลอดเลือดดำ", "back to the heart", "กลับสู่หัวใจ"),
        M("capillary", "หลอดเลือดฝอย", "very tiny blood vessel", "หลอดเลือดขนาดเล็กมาก"),
        M("red blood cell", "เซลล์เม็ดเลือดแดง", "carries oxygen", "นำออกซิเจน"),
        M("white blood cell", "เซลล์เม็ดเลือดขาว", "fights germs", "ต่อสู้กับเชื้อโรค"),
        M("platelets", "เกล็ดเลือด", "stop bleeding", "หยุดเลือด"),
        M("left ventricle", "ห้องล่างซ้าย", "pumps blood to the body", "สูบฉีดเลือดไปเลี้ยงร่างกาย"),
    ],
    "sort": sort(("Good or bad for your heart and blood?", "ดีหรือไม่ดีต่อหัวใจและเลือด"),
                 [("👍 Good for my heart", "ดีต่อหัวใจ"), ("👎 Bad for my heart", "ไม่ดีต่อหัวใจ")], [
        ("Drinking 2 liters of water a day", "ดื่มน้ำวันละ 2 ลิตร", 0, "Water is the main part of blood.", "น้ำเป็นส่วนประกอบหลักของเลือด"),
        ("Eating fried chicken skin every day", "กินหนังไก่ทอดทุกวัน", 1, "Too much fatty food is bad for the heart.", "อาหารที่มีไขมันมากเกินไปไม่ดีต่อหัวใจ"),
        ("Sleeping only 4 hours a night", "นอนเพียงคืนละ 4 ชั่วโมง", 1, "Sleep at least 6 to 8 hours a day.", "ควรนอนวันละอย่างน้อย 6 ถึง 8 ชั่วโมง"),
        ("Riding a bike after school", "ปั่นจักรยานหลังเลิกเรียน", 0, "Exercise keeps the heart muscle strong.", "การออกกำลังกายทำให้กล้ามเนื้อหัวใจแข็งแรง"),
        ("Laughing and having fun with friends", "หัวเราะและสนุกกับเพื่อน", 0, "Keep yourself happy and cheerful.", "ทำจิตใจให้ร่าเริงแจ่มใส"),
        ("Playing rough games that make you bleed", "เล่นเกมรุนแรงจนเลือดออก", 1, "Avoid rough play that could make you bleed.", "หลีกเลี่ยงการเล่นรุนแรงที่ทำให้เลือดออก"),
        ("A health check-up every year", "ตรวจสุขภาพทุกปี", 0, "A yearly check-up finds problems early.", "การตรวจสุขภาพทุกปีช่วยพบปัญหาได้เร็ว"),
        ("Eating egg yolk and liver", "กินไข่แดงและตับ", 0, "The book says these foods are good for the blood.", "หนังสือบอกว่าอาหารเหล่านี้ดีต่อเลือด"),
    ]),
    "quiz": [
        Q("Which organ pumps blood around the body?", "อวัยวะใดสูบฉีดเลือดไปทั่วร่างกาย", [("heart", "หัวใจ"), ("lungs", "ปอด"), ("nose", "จมูก"), ("liver", "ตับ")],
          "The heart is a strong muscle that pumps blood.", "หัวใจเป็นกล้ามเนื้อแข็งแรงที่สูบฉีดเลือด"),
        Q("How many chambers does the heart have?", "หัวใจมีกี่ห้อง", [("4", "4"), ("2", "2"), ("3", "3"), ("6", "6")],
          "The heart has 4 chambers: two atria and two ventricles.", "หัวใจมี 4 ห้อง คือ ห้องบน 2 ห้องและห้องล่าง 2 ห้อง"),
        Q("Which chamber pumps blood to the lungs?", "ห้องหัวใจใดสูบฉีดเลือดไปที่ปอด", [("right ventricle", "ห้องล่างขวา"), ("left ventricle", "ห้องล่างซ้าย"), ("left atrium", "ห้องบนซ้าย"), ("right atrium", "ห้องบนขวา")],
          "The right ventricle pumps blood to the lungs to pick up oxygen.", "ห้องล่างขวาสูบฉีดเลือดไปที่ปอดเพื่อรับออกซิเจน"),
        Q("Which chamber pumps blood to the whole body?", "ห้องหัวใจใดสูบฉีดเลือดไปเลี้ยงทั้งร่างกาย", [("left ventricle", "ห้องล่างซ้าย"), ("right ventricle", "ห้องล่างขวา"), ("right atrium", "ห้องบนขวา"), ("left atrium", "ห้องบนซ้าย")],
          "The left ventricle pumps blood to every part of the body, except the lungs.", "ห้องล่างซ้ายสูบฉีดเลือดไปเลี้ยงทุกส่วนของร่างกาย ยกเว้นปอด"),
        Q("Which blood vessels carry blood AWAY from the heart?", "หลอดเลือดใดนำเลือดออกจากหัวใจ", [("arteries", "หลอดเลือดแดง"), ("veins", "หลอดเลือดดำ"), ("alveoli", "ถุงลม"), ("platelets", "เกล็ดเลือด")],
          "Arteries carry blood away from the heart.", "หลอดเลือดแดงนำเลือดออกจากหัวใจ"),
        Q("Which blood vessels bring blood BACK to the heart?", "หลอดเลือดใดนำเลือดกลับสู่หัวใจ", [("veins", "หลอดเลือดดำ"), ("arteries", "หลอดเลือดแดง"), ("lungs", "ปอด"), ("ribs", "ซี่โครง")],
          "Veins bring used blood back to the heart.", "หลอดเลือดดำนำเลือดที่ใช้แล้วกลับสู่หัวใจ"),
        Q("Which blood cells fight germs?", "เซลล์เลือดใดต่อสู้กับเชื้อโรค", [("white blood cells", "เซลล์เม็ดเลือดขาว"), ("red blood cells", "เซลล์เม็ดเลือดแดง"), ("platelets", "เกล็ดเลือด"), ("capillaries", "หลอดเลือดฝอย")],
          "White blood cells fight germs.", "เซลล์เม็ดเลือดขาวต่อสู้กับเชื้อโรค"),
        Q("You cut your finger. What stops the bleeding?", "นิ้วถูกบาด อะไรช่วยหยุดเลือด", [("platelets", "เกล็ดเลือด"), ("red blood cells", "เซลล์เม็ดเลือดแดง"), ("veins", "หลอดเลือดดำ"), ("oxygen", "ออกซิเจน")],
          "Platelets make the blood clot, so the bleeding stops.", "เกล็ดเลือดทำให้เลือดแข็งตัว เลือดจึงหยุดไหล"),
        Q("Which blood cells carry oxygen?", "เซลล์เลือดใดนำออกซิเจน", [("red blood cells", "เซลล์เม็ดเลือดแดง"), ("white blood cells", "เซลล์เม็ดเลือดขาว"), ("platelets", "เกล็ดเลือด"), ("germs", "เชื้อโรค")],
          "Red blood cells carry oxygen and nutrients.", "เซลล์เม็ดเลือดแดงนำออกซิเจนและสารอาหาร"),
        Q("How much water should we drink every day?", "เราควรดื่มน้ำวันละเท่าไร", [("2 liters", "2 ลิตร"), ("2 glasses", "2 แก้ว"), ("5 liters", "5 ลิตร"), ("none", "ไม่ต้องดื่ม")],
          "Drink 2 liters of water every day. Water is the main part of blood.", "ดื่มน้ำวันละ 2 ลิตร น้ำเป็นส่วนประกอบหลักของเลือด"),
    ],
}

# ------------------------------------------------------------------ 4. GROWING UP
repro_words = [
    W("puberty", "วัยเจริญพันธุ์ / วัยแรกรุ่น", "The time, often around age 10 to 14, when a child's body starts to change into an adult's body.", "ช่วงเวลาที่ร่างกายของเด็กเริ่มเปลี่ยนเป็นร่างกายของผู้ใหญ่ มักอยู่ในช่วงอายุ 10 ถึง 14 ปี",
      "Puberty is a normal part of growing up.", "วัยแรกรุ่นเป็นเรื่องปกติของการเติบโต", emoji="🌱"),
    W("testes", "อัณฑะ", "The male organs that make sperm. One is called a testis.", "อวัยวะเพศชายที่สร้างตัวอสุจิ",
      "Boys' testes start making sperm at about age 12 to 13.", "อัณฑะของเด็กผู้ชายเริ่มสร้างตัวอสุจิเมื่ออายุประมาณ 12 ถึง 13 ปี", emoji="🧬"),
    W("sperm", "ตัวอสุจิ", "The male sex cell.", "เซลล์สืบพันธุ์เพศชาย", "Sperm are made in the testes.", "ตัวอสุจิสร้างขึ้นในอัณฑะ", emoji="🧬"),
    W("ovary", "รังไข่", "A female organ that makes and releases egg cells. There are two ovaries.", "อวัยวะเพศหญิงที่สร้างและปล่อยเซลล์ไข่ มี 2 ข้าง",
      "An ovary releases one egg about once a month.", "รังไข่ปล่อยไข่ประมาณเดือนละหนึ่งใบ", emoji="🥚"),
    W("egg cell", "เซลล์ไข่", "The female sex cell. It is also called an ovum.", "เซลล์สืบพันธุ์เพศหญิง",
      "Girls' ovaries start releasing egg cells at about age 12.", "รังไข่ของเด็กผู้หญิงเริ่มปล่อยเซลล์ไข่เมื่ออายุประมาณ 12 ปี", emoji="🥚"),
    W("fallopian tube", "ท่อนำไข่", "The tube that carries the egg from the ovary to the uterus.", "ท่อที่นำไข่จากรังไข่ไปสู่มดลูก",
      "The egg travels along the fallopian tube.", "ไข่เดินทางไปตามท่อนำไข่", emoji="〰️"),
    W("uterus", "มดลูก", "The organ where a baby grows before it is born. It is also called the womb.", "อวัยวะที่ทารกเจริญเติบโตก่อนคลอด",
      "A baby grows inside the uterus for about 9 months.", "ทารกเติบโตในมดลูกประมาณ 9 เดือน", emoji="🤰"),
    W("vagina", "ช่องคลอด", "The passage from the uterus to the outside of the body. Menstrual blood and babies come out this way.", "ช่องทางจากมดลูกสู่ภายนอกร่างกาย เลือดประจำเดือนและทารกออกมาทางนี้",
      "Menstrual blood leaves the body through the vagina.", "เลือดประจำเดือนออกจากร่างกายทางช่องคลอด", emoji="➡️"),
    W("menstruation", "การมีประจำเดือน", "When the lining of the uterus comes out of the body as blood, about once a month. It is also called a period.", "เมื่อผนังมดลูกหลุดลอกออกมาเป็นเลือด ประมาณเดือนละครั้ง",
      "Menstruation is normal and healthy.", "การมีประจำเดือนเป็นเรื่องปกติและแสดงว่าร่างกายแข็งแรง", emoji="📅"),
    W("hygiene", "สุขอนามัย", "Keeping your body clean to stay healthy.", "การรักษาความสะอาดของร่างกายเพื่อสุขภาพที่ดี",
      "Good hygiene means changing into clean, dry underwear every day.", "สุขอนามัยที่ดีคือการเปลี่ยนชุดชั้นในที่สะอาดและแห้งทุกวัน", emoji="🧼"),
]

growing = {
    "id": "repro", "title": "Reproductive System", "short": "Growing Up", "pages": "Book p.11 to 14",
    "learn": [
        L("Learn", "What is the reproductive system?", "ระบบสืบพันธุ์คืออะไร", page="📖 p.11", lines=[
            ("The reproductive system lets people have babies, so the human race goes on.", "ระบบสืบพันธุ์ทำให้มนุษย์มีลูกได้ มนุษย์จึงดำรงเผ่าพันธุ์ต่อไป"),
            ("It starts working at <b>puberty</b>, when a child's body grows into an adult's body.", "ระบบนี้เริ่มทำงานเมื่อถึงวัยแรกรุ่น ซึ่งร่างกายเด็กเติบโตเป็นร่างกายผู้ใหญ่"),
            ("Boys and girls have different reproductive organs.", "เด็กผู้ชายและเด็กผู้หญิงมีอวัยวะสืบพันธุ์ที่แตกต่างกัน"),
        ], table=[
            ["", "👦 Boys<br>เด็กผู้ชาย", "👧 Girls<br>เด็กผู้หญิง"],
            ["Main organ<br>อวัยวะหลัก", "testes<br>อัณฑะ", "ovaries<br>รังไข่"],
            ["Sex cell made<br>เซลล์สืบพันธุ์", "sperm<br>ตัวอสุจิ", "egg cells (ova)<br>เซลล์ไข่"],
            ["Starts at about<br>เริ่มเมื่ออายุประมาณ", "12 to 13 years old<br>12 ถึง 13 ปี", "12 years old<br>12 ปี"],
        ], note=("Everyone starts puberty at a different time. That is normal!", "แต่ละคนเข้าสู่วัยแรกรุ่นไม่พร้อมกัน เป็นเรื่องปกติ")),
        L("Learn", "Male reproductive organs", "อวัยวะสืบพันธุ์เพศชาย", page="📖 p.12 to 13", lines=[
            ("<b>Testes</b>: make sperm.", "อัณฑะ: สร้างตัวอสุจิ"),
            ("<b>Scrotum</b>: the skin bag that holds the testes. It keeps them 3 to 5 °C cooler than the body, which is best for sperm.", "ถุงอัณฑะ: ถุงผิวหนังที่หุ้มอัณฑะ ทำให้อัณฑะเย็นกว่าร่างกาย 3 ถึง 5 °C ซึ่งเหมาะกับตัวอสุจิ"),
            ("<b>Epididymis</b>: stores the sperm.", "หลอดเก็บอสุจิ: เก็บตัวอสุจิ"),
            ("<b>Vas deferens</b>: a tube that carries the sperm.", "หลอดนำอสุจิ: ท่อที่ลำเลียงตัวอสุจิ"),
            ("<b>Seminal vesicle</b> and <b>prostate gland</b>: make liquids that feed and protect the sperm.", "ถุงน้ำอสุจิและต่อมลูกหมาก: สร้างของเหลวที่ให้อาหารและปกป้องตัวอสุจิ"),
        ]),
        L("Learn", "Female reproductive organs", "อวัยวะสืบพันธุ์เพศหญิง", page="📖 p.12", lines=[
            ("🥚 <b>Ovaries</b>: there are two. They release egg cells.", "🥚 รังไข่: มี 2 ข้าง ทำหน้าที่ปล่อยเซลล์ไข่"),
            ("〰️ <b>Fallopian tubes</b>: the path for the egg to travel from the ovary to the uterus.", "〰️ ท่อนำไข่: ทางเดินของไข่จากรังไข่ไปสู่มดลูก"),
            ("🤰 <b>Uterus</b>: where a baby grows.", "🤰 มดลูก: ที่ที่ทารกเจริญเติบโต"),
            ("➡️ <b>Vagina</b>: the passage to the outside of the body. Menstrual blood leaves this way, and a baby is born this way.", "➡️ ช่องคลอด: ทางออกสู่ภายนอกร่างกาย เลือดประจำเดือนออกทางนี้ และทารกคลอดออกมาทางนี้"),
        ]),
        L("Learn", "The monthly cycle", "รอบเดือน", page="📖 p.13", img=IMG + "cycle.svg", lines=[
            ("After puberty, a girl's body gets ready for a baby about once a month. This is the <b>menstrual cycle</b>. It is often about 28 days.", "หลังวัยแรกรุ่น ร่างกายของผู้หญิงจะเตรียมพร้อมสำหรับการมีลูกประมาณเดือนละครั้ง เรียกว่า รอบประจำเดือน มักยาวประมาณ 28 วัน"),
            ("1) <b>Menstrual phase</b>: the lining of the uterus comes out as blood. This is a <b>period</b>. It lasts 3 to 7 days.", "1) ระยะมีประจำเดือน: ผนังมดลูกหลุดลอกออกมาเป็นเลือด เรียกว่า ประจำเดือน นาน 3 ถึง 7 วัน"),
            ("2) <b>Follicular phase</b>: a hormone called FSH makes an egg start to ripen. The lining of the uterus gets thicker.", "2) ระยะฟอลลิคูลาร์: ฮอร์โมนชื่อ FSH ทำให้ไข่เริ่มสุก ผนังมดลูกหนาขึ้น"),
            ("3) <b>Ovulation</b>: the ripe egg leaves the ovary and travels to the uterus.", "3) ระยะไข่ตก: ไข่ที่สุกแล้วออกจากรังไข่และเดินทางไปที่มดลูก"),
            ("4) <b>Luteal phase</b>: if the egg is not fertilized, it breaks apart and a new period begins.", "4) ระยะลูเทียล: ถ้าไข่ไม่ได้รับการปฏิสนธิ ไข่จะสลายไป และเริ่มมีประจำเดือนรอบใหม่"),
        ], note=("Periods are normal and healthy. If you have questions, talk to a parent, a teacher or a school nurse.", "ประจำเดือนเป็นเรื่องปกติและแสดงว่าร่างกายแข็งแรง ถ้ามีคำถาม ให้คุยกับผู้ปกครอง ครู หรือพยาบาลโรงเรียน")),
        L("Care", "Taking care of the reproductive system", "การดูแลระบบสืบพันธุ์", page="📖 p.14", lines=[
            ("1) Keep clean: wash your private parts when you bathe and after using the toilet. Always wear clean, dry underwear.", "1) รักษาความสะอาด: ล้างอวัยวะเพศเมื่ออาบน้ำและหลังเข้าห้องน้ำ สวมชุดชั้นในที่สะอาดและแห้งเสมอ"),
            ("2) Eat healthy food.", "2) กินอาหารที่มีประโยชน์"),
            ("3) Exercise often and get enough rest.", "3) ออกกำลังกายสม่ำเสมอและพักผ่อนให้เพียงพอ"),
            ("4) Stay happy, cheerful and free from stress.", "4) ทำจิตใจให้ร่าเริงแจ่มใส ไม่เครียด"),
            ("5) If you have itching, pain, or a bad smell there, see a doctor.", "5) ถ้ามีอาการคัน เจ็บ หรือมีกลิ่นผิดปกติ ให้ไปพบแพทย์"),
        ]),
        L("Summary", "3 systems, 3 big jobs", "3 ระบบ 3 หน้าที่สำคัญ", page="📖 p.14", lines=[
            ("🫁 The respiratory system helps us stay alive.", "🫁 ระบบหายใจช่วยให้เรามีชีวิตอยู่"),
            ("🫀 The circulatory system brings nutrients to every part of the body, so we grow.", "🫀 ระบบไหลเวียนเลือดนำสารอาหารไปสู่ทุกส่วนของร่างกาย เราจึงเติบโตได้"),
            ("🌱 The reproductive system keeps the human race going.", "🌱 ระบบสืบพันธุ์ทำให้มนุษย์ดำรงเผ่าพันธุ์ต่อไป"),
        ]),
    ],
    "words": repro_words,
    "match": [
        M("testes", "อัณฑะ", "make sperm", "สร้างตัวอสุจิ"),
        M("ovary", "รังไข่", "releases eggs", "ปล่อยไข่"),
        M("fallopian tube", "ท่อนำไข่", "path from ovary to uterus", "ทางจากรังไข่ไปมดลูก"),
        M("uterus", "มดลูก", "where a baby grows", "ที่ที่ทารกเติบโต"),
        M("scrotum", "ถุงอัณฑะ", "keeps the testes cool", "ทำให้อัณฑะเย็น"),
        M("epididymis", "หลอดเก็บอสุจิ", "stores sperm", "เก็บตัวอสุจิ"),
        M("menstruation", "การมีประจำเดือน", "a period", "ประจำเดือน"),
    ],
    "sort": sort(("Boy or girl reproductive organ?", "อวัยวะสืบพันธุ์ของผู้ชายหรือผู้หญิง"),
                 [("👦 Male", "เพศชาย"), ("👧 Female", "เพศหญิง")], [
        ("testes", "อัณฑะ", 0, "Testes make sperm. They are male organs.", "อัณฑะสร้างตัวอสุจิ เป็นอวัยวะเพศชาย"),
        ("ovary", "รังไข่", 1, "Ovaries release eggs. They are female organs.", "รังไข่ปล่อยไข่ เป็นอวัยวะเพศหญิง"),
        ("uterus", "มดลูก", 1, "A baby grows in the uterus.", "ทารกเติบโตในมดลูก"),
        ("scrotum", "ถุงอัณฑะ", 0, "The scrotum holds the testes.", "ถุงอัณฑะหุ้มอัณฑะ"),
        ("fallopian tube", "ท่อนำไข่", 1, "The egg travels along the fallopian tube.", "ไข่เดินทางไปตามท่อนำไข่"),
        ("prostate gland", "ต่อมลูกหมาก", 0, "The prostate gland makes a liquid for sperm.", "ต่อมลูกหมากสร้างของเหลวให้ตัวอสุจิ"),
        ("vagina", "ช่องคลอด", 1, "The vagina leads from the uterus to the outside.", "ช่องคลอดเป็นทางจากมดลูกสู่ภายนอก"),
        ("epididymis", "หลอดเก็บอสุจิ", 0, "The epididymis stores sperm.", "หลอดเก็บอสุจิเก็บตัวอสุจิ"),
    ]),
    "quiz": [
        Q("When does the reproductive system start working?", "ระบบสืบพันธุ์เริ่มทำงานเมื่อใด", [("at puberty", "เมื่อถึงวัยแรกรุ่น"), ("when we are born", "ตั้งแต่เกิด"), ("at age 5", "เมื่ออายุ 5 ปี"), ("when we are old", "เมื่อแก่ตัว")],
          "It starts working at puberty.", "ระบบนี้เริ่มทำงานเมื่อถึงวัยแรกรุ่น"),
        Q("Which organs make sperm?", "อวัยวะใดสร้างตัวอสุจิ", [("testes", "อัณฑะ"), ("ovaries", "รังไข่"), ("lungs", "ปอด"), ("uterus", "มดลูก")],
          "The testes make sperm.", "อัณฑะสร้างตัวอสุจิ"),
        Q("Which organs release egg cells?", "อวัยวะใดปล่อยเซลล์ไข่", [("ovaries", "รังไข่"), ("testes", "อัณฑะ"), ("heart", "หัวใจ"), ("scrotum", "ถุงอัณฑะ")],
          "The ovaries release egg cells.", "รังไข่ปล่อยเซลล์ไข่"),
        Q("Where does a baby grow?", "ทารกเติบโตที่ใด", [("uterus", "มดลูก"), ("ovary", "รังไข่"), ("stomach", "กระเพาะอาหาร"), ("fallopian tube", "ท่อนำไข่")],
          "A baby grows in the uterus.", "ทารกเติบโตในมดลูก"),
        Q("What carries the egg from the ovary to the uterus?", "อะไรนำไข่จากรังไข่ไปสู่มดลูก", [("fallopian tube", "ท่อนำไข่"), ("vagina", "ช่องคลอด"), ("vein", "หลอดเลือดดำ"), ("trachea", "หลอดลม")],
          "The fallopian tube is the path for the egg.", "ท่อนำไข่เป็นทางเดินของไข่"),
        Q("What keeps the testes 3 to 5 °C cooler than the body?", "อะไรทำให้อัณฑะเย็นกว่าร่างกาย 3 ถึง 5 °C", [("scrotum", "ถุงอัณฑะ"), ("prostate gland", "ต่อมลูกหมาก"), ("ovary", "รังไข่"), ("diaphragm", "กะบังลม")],
          "The scrotum keeps the testes cooler, which is best for sperm.", "ถุงอัณฑะทำให้อัณฑะเย็นลง ซึ่งเหมาะกับตัวอสุจิ"),
        Q("A menstrual cycle is often about how long?", "รอบประจำเดือนมักยาวประมาณเท่าไร", [("28 days", "28 วัน"), ("7 days", "7 วัน"), ("1 year", "1 ปี"), ("12 hours", "12 ชั่วโมง")],
          "A cycle is often about 28 days.", "รอบเดือนมักยาวประมาณ 28 วัน"),
        Q("At about what age do girls usually start releasing eggs?", "เด็กผู้หญิงมักเริ่มปล่อยไข่เมื่ออายุประมาณเท่าไร", [("12", "12"), ("5", "5"), ("20", "20"), ("30", "30")],
          "Girls usually start at about age 12.", "เด็กผู้หญิงมักเริ่มเมื่ออายุประมาณ 12 ปี"),
        Q("Which is good hygiene for your private parts?", "ข้อใดเป็นสุขอนามัยที่ดีของอวัยวะเพศ", [("wear clean, dry underwear", "สวมชุดชั้นในที่สะอาดและแห้ง"), ("wear wet underwear", "สวมชุดชั้นในที่เปียก"), ("never wash", "ไม่ล้างเลย"), ("share underwear", "ใช้ชุดชั้นในร่วมกับคนอื่น")],
          "Always wear clean, dry underwear.", "สวมชุดชั้นในที่สะอาดและแห้งเสมอ"),
        Q("You have itching and pain there. What should you do?", "ถ้ามีอาการคันและเจ็บที่อวัยวะเพศ ควรทำอย่างไร", [("see a doctor", "ไปพบแพทย์"), ("hide it", "ปิดบังไว้"), ("scratch it more", "เกาให้มากขึ้น"), ("do nothing", "ไม่ทำอะไร")],
          "See a doctor for help.", "ไปพบแพทย์เพื่อรับการรักษา"),
    ],
}

# ------------------------------------------------------------------ 5. BOOK ACTIVITIES (p.15 to 17, answers from the answer key)
A1 = lambda n: (f"Activity 1: Part {n}", f"กิจกรรมที่ 1: ส่วนที่ {n}")
A2 = lambda n: (f"Activity 2: Organ {n}", f"กิจกรรมที่ 2: อวัยวะที่ {n}")
A3 = lambda n: (f"Activity 3: Chamber {n}", f"กิจกรรมที่ 3: ห้องที่ {n}")
A5 = lambda n: (f"Activity 5: Item {n}", f"กิจกรรมที่ 5: ข้อ {n}")
A5_INST = ("Is it a good way to take care of the body systems? Tap ✓ (yes) or ✗ (no).", "เป็นวิธีดูแลระบบร่างกายที่ถูกต้องหรือไม่ แตะ ✓ (ใช่) หรือ ✗ (ไม่ใช่)")

# Activity 5: (English, Thai, right answer, why English, why Thai). Right answers copied from the answer key.
ACT5 = [
    ("Stay in the area with fresh air.", "อยู่ในที่ที่มีอากาศบริสุทธิ์", "✓", "Fresh air has more oxygen for the respiratory system.", "อากาศบริสุทธิ์มีออกซิเจนมากกว่า ดีต่อระบบหายใจ"),
    ("Eat a lot of meat to promote growth.", "กินเนื้อสัตว์มาก ๆ เพื่อให้เจริญเติบโต", "✗", "Too much of one food is not healthy. Eat many kinds of food from the 5 food groups.", "กินอาหารอย่างเดียวมากเกินไปไม่ดีต่อสุขภาพ ควรกินอาหารให้ครบ 5 หมู่"),
    ("Smoke in smoking areas.", "สูบบุหรี่ในเขตสูบบุหรี่", "✗", "Smoking anywhere hurts the lungs and can cause lung cancer.", "การสูบบุหรี่ที่ไหนก็ทำร้ายปอดและทำให้เกิดมะเร็งปอดได้"),
    ("Extreme exercise helps reduce stomachache when having a period.", "การออกกำลังกายหนักมากช่วยลดอาการปวดท้องเมื่อมีประจำเดือน", "✗", "Very hard exercise during a period is not a good idea. Gentle exercise and rest are better.", "การออกกำลังกายหนักมากขณะมีประจำเดือนไม่ใช่ความคิดที่ดี ควรออกกำลังกายเบา ๆ และพักผ่อน"),
    ("Sleep under the tree at nighttime in order to get oxygen into the body.", "นอนใต้ต้นไม้ตอนกลางคืนเพื่อรับออกซิเจนเข้าสู่ร่างกาย", "✗", "At night, trees do not make oxygen. They give off carbon dioxide.", "ตอนกลางคืนต้นไม้ไม่ได้สร้างออกซิเจน แต่ปล่อยคาร์บอนไดออกไซด์ออกมา"),
    ("Clean the sex organ every time after using the toilet.", "ทำความสะอาดอวัยวะเพศทุกครั้งหลังเข้าห้องน้ำ", "✓", "Keeping clean is a way to care for the reproductive system.", "การรักษาความสะอาดเป็นวิธีดูแลระบบสืบพันธุ์"),
    ("Eat 5 food groups with various types in each of them.", "กินอาหารให้ครบ 5 หมู่และหลากหลายในแต่ละหมู่", "✓", "A healthy, varied diet helps every body system.", "อาหารที่มีประโยชน์และหลากหลายช่วยให้ทุกระบบของร่างกายแข็งแรง"),
    ("Do not dry the sex organ with a towel because it will rub against the organ and cause the inflammation.", "ไม่เช็ดอวัยวะเพศด้วยผ้าเช็ดตัว เพราะจะเสียดสีและทำให้อักเสบ", "✗", "We should dry the area gently and wear dry underwear. Staying wet is not healthy.", "ควรซับให้แห้งเบา ๆ และสวมชุดชั้นในที่แห้ง การปล่อยให้เปียกไม่ดีต่อสุขภาพ"),
    ("Always be cheerful.", "ร่าเริงแจ่มใสอยู่เสมอ", "✓", "Being happy and cheerful is good for every system.", "การมีจิตใจร่าเริงแจ่มใสดีต่อทุกระบบ"),
    ("Do not play dangerously and forcefully.", "ไม่เล่นอย่างอันตรายและรุนแรง", "✓", "Rough play can cause injuries and bleeding.", "การเล่นรุนแรงอาจทำให้บาดเจ็บและเลือดออก"),
    ("Sleep at least 3-4 hours a day.", "นอนหลับอย่างน้อยวันละ 3 ถึง 4 ชั่วโมง", "✗", "3 to 4 hours is too little. We need at least 6 to 8 hours a day.", "3 ถึง 4 ชั่วโมงน้อยเกินไป เราต้องนอนอย่างน้อยวันละ 6 ถึง 8 ชั่วโมง"),
    ("Drink clean water when the body is in need.", "ดื่มน้ำสะอาดเมื่อร่างกายต้องการ", "✓", "Water is the main part of blood.", "น้ำเป็นส่วนประกอบหลักของเลือด"),
    ("Exercise regularly.", "ออกกำลังกายสม่ำเสมอ", "✓", "Exercise makes the heart and lungs strong.", "การออกกำลังกายทำให้หัวใจและปอดแข็งแรง"),
    ("Wear only one sanitary napkin per day when having a period.", "ใช้ผ้าอนามัยเพียงแผ่นเดียวต่อวันเมื่อมีประจำเดือน", "✗", "Pads should be changed several times a day to stay clean.", "ควรเปลี่ยนผ้าอนามัยหลายครั้งต่อวันเพื่อความสะอาด"),
    ("Have annual medical check-ups.", "ตรวจสุขภาพประจำปี", "✓", "A yearly check-up is a way to care for the circulatory system.", "การตรวจสุขภาพทุกปีเป็นวิธีดูแลระบบไหลเวียนเลือด"),
]
# The answer key from the book (p.17), typed in a second time on its own so the two lists can be compared.
KEY5 = "✓✗✗✗✗✓✓✗✓✓✗✓✓✗✓"
assert "".join(a[2] for a in ACT5) == KEY5, "Activity 5 answers do not match the answer key"

activities = {
    "id": "acts", "title": "Chapter 1 Activities", "short": "Activities", "pages": "Book p.15 to 17",
    "learn": [
        L("Activities", "Book Activities: pages 15 to 17", "กิจกรรมในหนังสือ หน้า 15 ถึง 17", page="📖 p.15 to 17", lines=[
            ("Open your book to page 15. Do each activity in your book first.", "เปิดหนังสือหน้า 15 ทำกิจกรรมแต่ละข้อในหนังสือก่อน"),
            ("Then tap <b>📖 Book Activities</b> to check your answers one by one.", "จากนั้นแตะ 📖 กิจกรรมในหนังสือ เพื่อตรวจคำตอบทีละข้อ"),
            ("Activity 1: breathing in. Activity 2: female organs. Activity 3: the 4 heart chambers. Activity 4: ways to take care. Activity 5: ✓ or ✗.", "กิจกรรมที่ 1: การหายใจเข้า กิจกรรมที่ 2: อวัยวะเพศหญิง กิจกรรมที่ 3: ห้องหัวใจ 4 ห้อง กิจกรรมที่ 4: วิธีดูแล กิจกรรมที่ 5: ✓ หรือ ✗"),
        ]),
    ],
    "book": [
        X(A1(1), 15, ("Breathing in, step 1: Where does the air come in?", "หายใจเข้า ขั้นที่ 1: อากาศเข้าทางไหน"),
          answer=("The air enters the body through the nose.", "อากาศเข้าสู่ร่างกายทางจมูก"), hint=("It is in the middle of your face.", "อยู่ตรงกลางใบหน้า"), key=True),
        X(A1(2), 15, ("Breathing in, step 2: What do the ribs do?", "หายใจเข้า ขั้นที่ 2: ซี่โครงทำอะไร"),
          answer=("The ribs move up and out.", "ซี่โครงยกขึ้นและออก"), hint=("Put your hands on your ribs and breathe in deeply.", "วางมือบนซี่โครงแล้วหายใจเข้าลึก ๆ"), key=True),
        X(A1(3), 15, ("Breathing in, step 3: What do the lungs do?", "หายใจเข้า ขั้นที่ 3: ปอดทำอะไร"),
          answer=("The lungs expand.", "ปอดขยายตัว"), hint=("They fill with air like a balloon.", "ปอดเต็มไปด้วยอากาศเหมือนลูกโป่ง"), key=True),
        X(A1(4), 15, ("Breathing in, step 4: What does the diaphragm do?", "หายใจเข้า ขั้นที่ 4: กะบังลมทำอะไร"),
          answer=("The diaphragm contracts and moves down.", "กะบังลมหดตัวและเลื่อนลง"), hint=("It makes more room for the lungs.", "ทำให้ปอดมีที่ว่างมากขึ้น"), key=True),
        X(("Activity 1: Question 1", "กิจกรรมที่ 1: คำถามข้อ 1"), 15, ("What does the picture show?", "ภาพนี้แสดงอะไร"),
          answer=("Nose, trachea, ribs, diaphragm, and lungs", "จมูก หลอดลม ซี่โครง กะบังลม และปอด"), key=True),
        X(("Activity 1: Question 2", "กิจกรรมที่ 1: คำถามข้อ 2"), 15, ("What organs are the air passageways?", "อวัยวะใดเป็นทางผ่านของอากาศ"),
          answer=("The nose and the trachea are the air passageways.", "จมูกและหลอดลมเป็นทางผ่านของอากาศ"), key=True),
        X(("Activity 1: Question 3", "กิจกรรมที่ 1: คำถามข้อ 3"), 15, ("What are the functions of the ribs, the diaphragm and the lungs?", "ซี่โครง กะบังลม และปอดมีหน้าที่อะไร"),
          answer=("The ribs help the chest get bigger and smaller. The diaphragm lets the lungs expand. The lungs swap gases: oxygen and carbon dioxide.",
                  "ซี่โครงช่วยให้ช่องอกขยายและหดตัว กะบังลมช่วยให้ปอดขยายตัว ปอดทำหน้าที่แลกเปลี่ยนแก๊สออกซิเจนและคาร์บอนไดออกไซด์"),
          hint=("Write one job for each: ribs, diaphragm, lungs.", "เขียนหน้าที่ของแต่ละอย่าง: ซี่โครง กะบังลม ปอด"), key=True),
        X(A2(1), 15, ("Female reproductive system: name organ 1 and its function.", "ระบบสืบพันธุ์เพศหญิง: บอกชื่ออวัยวะที่ 1 และหน้าที่"),
          answer=("Fallopian tube: the pathway for a fertilized egg to get into the uterus.", "ท่อนำไข่: ทางเดินของไข่ที่ได้รับการปฏิสนธิไปสู่มดลูก"),
          hint=("It is the thin tube at the top, between the ovary and the uterus.", "เป็นท่อเล็กด้านบน อยู่ระหว่างรังไข่กับมดลูก"), key=True),
        X(A2(2), 15, ("Female reproductive system: name organ 2 and its function.", "ระบบสืบพันธุ์เพศหญิง: บอกชื่ออวัยวะที่ 2 และหน้าที่"),
          answer=("Ovary: releases the egg.", "รังไข่: ปล่อยไข่"), hint=("There are two, one on each side.", "มี 2 ข้าง ข้างละหนึ่ง"), key=True),
        X(A2(3), 15, ("Female reproductive system: name organ 3 and its function.", "ระบบสืบพันธุ์เพศหญิง: บอกชื่ออวัยวะที่ 3 และหน้าที่"),
          answer=("Uterus: the place in which a baby develops.", "มดลูก: ที่ที่ทารกเจริญเติบโต"), hint=("It is in the middle.", "อยู่ตรงกลาง"), key=True),
        X(A2(4), 15, ("Female reproductive system: name organ 4 and its function.", "ระบบสืบพันธุ์เพศหญิง: บอกชื่ออวัยวะที่ 4 และหน้าที่"),
          answer=("Vagina: the pathway for sperm to get into the uterus.", "ช่องคลอด: ทางเดินของตัวอสุจิเข้าสู่มดลูก"), hint=("It is at the bottom.", "อยู่ด้านล่างสุด"), key=True),
        X(A3(1), 16, ("Name this chamber and its function: the top room on the right side of the heart.", "บอกชื่อห้องหัวใจนี้และหน้าที่: ห้องบนซีกขวาของหัวใจ"),
          answer=("Right atrium: receives used blood from every part of the body and passes it to the right ventricle.", "ห้องบนขวา: รับเลือดที่ใช้แล้วจากทุกส่วนของร่างกายและส่งต่อไปห้องล่างขวา"), key=True),
        X(A3(2), 16, ("Name this chamber and its function: the top room on the left side of the heart.", "บอกชื่อห้องหัวใจนี้และหน้าที่: ห้องบนซีกซ้ายของหัวใจ"),
          answer=("Left atrium: receives oxygen-rich blood from the lungs and passes it to the left ventricle.", "ห้องบนซ้าย: รับเลือดที่มีออกซิเจนมากจากปอดและส่งต่อไปห้องล่างซ้าย"), key=True),
        X(A3(3), 16, ("Name this chamber and its function: the bottom room on the right side of the heart.", "บอกชื่อห้องหัวใจนี้และหน้าที่: ห้องล่างซีกขวาของหัวใจ"),
          answer=("Right ventricle: receives blood from the right atrium and pumps it to the lungs to pick up oxygen.", "ห้องล่างขวา: รับเลือดจากห้องบนขวาและสูบฉีดไปที่ปอดเพื่อรับออกซิเจน"), key=True),
        X(A3(4), 16, ("Name this chamber and its function: the bottom room on the left side of the heart.", "บอกชื่อห้องหัวใจนี้และหน้าที่: ห้องล่างซีกซ้ายของหัวใจ"),
          answer=("Left ventricle: receives blood from the left atrium and pumps it to every part of the body, except the lungs.", "ห้องล่างซ้าย: รับเลือดจากห้องบนซ้ายและสูบฉีดไปเลี้ยงทุกส่วนของร่างกาย ยกเว้นปอด"), key=True),
        X(("Activity 4: Respiratory System", "กิจกรรมที่ 4: ระบบหายใจ"), 16, ("Write at least 3 ways to take care of the respiratory system.", "เขียนวิธีดูแลระบบหายใจอย่างน้อย 3 วิธี"), kind="open",
          answer=("1. Stay in the area with clean air. 2. Always keep the body warm. 3. Do not smoke. 4. Stay away from people with respiratory diseases.",
                  "1. อยู่ในที่ที่มีอากาศบริสุทธิ์ 2. รักษาร่างกายให้อบอุ่นเสมอ 3. ไม่สูบบุหรี่ 4. อยู่ห่างจากผู้ป่วยโรคทางเดินหายใจ"),
          hint=("Look back at the Learn card \"Taking care of the respiratory system\".", "ย้อนกลับไปดูบัตรเรียนรู้ \"การดูแลระบบหายใจ\""), key=True),
        X(("Activity 4: Reproductive System", "กิจกรรมที่ 4: ระบบสืบพันธุ์"), 16, ("Write at least 3 ways to take care of the reproductive system.", "เขียนวิธีดูแลระบบสืบพันธุ์อย่างน้อย 3 วิธี"), kind="open",
          answer=("1. Keep clean by washing the private parts. 2. Wash your underwear regularly. 3. Do not wear wet underwear. 4. If something feels wrong there, see a doctor right away.",
                  "1. รักษาความสะอาดโดยล้างอวัยวะเพศ 2. ซักชุดชั้นในเป็นประจำ 3. ไม่สวมชุดชั้นในที่เปียก 4. ถ้ารู้สึกผิดปกติ ให้ไปพบแพทย์ทันที"),
          hint=("Think about keeping clean and dry.", "นึกถึงการรักษาความสะอาดและความแห้ง"), key=True),
    ] + [
        X(A5(n), 17, (en, th), choices=["✓", "✗"], right=0 if r == "✓" else 1,
          answer=("✓ Yes, this is a good way." if r == "✓" else "✗ No, this is not a good way.", "✓ ใช่ เป็นวิธีที่ดี" if r == "✓" else "✗ ไม่ใช่ ไม่ใช่วิธีที่ดี"),
          why=(why, whyth), inst=A5_INST, key=True)
        for n, (en, th, r, why, whyth) in enumerate(ACT5, 1)
    ],
}

# ------------------------------------------------------------------ PRACTICE AND UNIT TEST BANK
S1, S2, S3, S4 = "Body systems · Book p.2", "Breathing · Book p.4 to 6", "Heart and Blood · Book p.7 to 10", "Growing Up · Book p.11 to 14"
bank = [
    B("A group of organs that work together is called a…", "กลุ่มของอวัยวะที่ทำงานร่วมกัน เรียกว่า…", [("body system", "ระบบร่างกาย"), ("cell", "เซลล์"), ("muscle", "กล้ามเนื้อ"), ("bone", "กระดูก")],
      "A body system is a group of organs that work together.", "ระบบร่างกายคือกลุ่มของอวัยวะที่ทำงานร่วมกัน", S1),
    B("Which body system helps us breathe?", "ระบบใดช่วยให้เราหายใจ", [("respiratory system", "ระบบหายใจ"), ("circulatory system", "ระบบไหลเวียนเลือด"), ("reproductive system", "ระบบสืบพันธุ์"), ("digestive system", "ระบบย่อยอาหาร")],
      "The respiratory system helps us breathe.", "ระบบหายใจช่วยให้เราหายใจ", S1),
    B("The heart and blood belong to which system?", "หัวใจและเลือดอยู่ในระบบใด", [("circulatory system", "ระบบไหลเวียนเลือด"), ("respiratory system", "ระบบหายใจ"), ("reproductive system", "ระบบสืบพันธุ์"), ("digestive system", "ระบบย่อยอาหาร")],
      "The heart, blood vessels and blood make up the circulatory system.", "หัวใจ หลอดเลือด และเลือดประกอบกันเป็นระบบไหลเวียนเลือด", S1),
    B("Which gas do our cells need?", "เซลล์ของเราต้องการแก๊สใด", [("oxygen", "ออกซิเจน"), ("carbon dioxide", "คาร์บอนไดออกไซด์"), ("smoke", "ควัน"), ("steam", "ไอน้ำ")],
      "Every cell needs oxygen.", "ทุกเซลล์ต้องการออกซิเจน", S2),
    B("Which is a waste gas that we breathe out?", "แก๊สของเสียที่เราหายใจออกคืออะไร", [("carbon dioxide", "คาร์บอนไดออกไซด์"), ("oxygen", "ออกซิเจน"), ("air", "อากาศ"), ("nutrients", "สารอาหาร")],
      "We breathe out carbon dioxide.", "เราหายใจเอาคาร์บอนไดออกไซด์ออก", S2),
    B("Which part of the respiratory system is also a dust filter?", "ส่วนใดของระบบหายใจทำหน้าที่กรองฝุ่นด้วย", [("nose", "จมูก"), ("lungs", "ปอด"), ("alveoli", "ถุงลม"), ("diaphragm", "กะบังลม")],
      "The nose is an air passageway and a dust filter.", "จมูกเป็นทางผ่านของอากาศและกรองฝุ่น", S2),
    B("The trachea is…", "หลอดลมคือ…", [("a tube that takes air to the lungs", "ท่อที่นำอากาศไปสู่ปอด"), ("a blood vessel", "หลอดเลือด"), ("a heart chamber", "ห้องหัวใจ"), ("a kind of blood cell", "เซลล์เลือดชนิดหนึ่ง")],
      "The trachea is a tube that takes air down to the lungs.", "หลอดลมเป็นท่อที่นำอากาศลงไปสู่ปอด", S2),
    B("What are the alveoli?", "ถุงลมคืออะไร", [("tiny air sacs in the lungs", "ถุงลมเล็ก ๆ ในปอด"), ("bones in the chest", "กระดูกในหน้าอก"), ("parts of the heart", "ส่วนของหัวใจ"), ("germs", "เชื้อโรค")],
      "The alveoli are tiny air sacs in the lungs where gases swap.", "ถุงลมคือถุงเล็ก ๆ ในปอด เป็นที่แลกเปลี่ยนแก๊ส", S2),
    B("When we breathe in, the ribs…", "เมื่อหายใจเข้า ซี่โครง…", [("move up and out", "ยกขึ้นและออก"), ("move down and in", "ลดลงและเข้า"), ("do not move", "ไม่ขยับ"), ("break", "หัก")],
      "Breathing in: the ribs move up and out.", "หายใจเข้า: ซี่โครงยกขึ้นและออก", S2),
    B("When we breathe out, the diaphragm…", "เมื่อหายใจออก กะบังลม…", [("relaxes and moves up", "คลายตัวและเลื่อนขึ้น"), ("contracts and moves down", "หดตัวและเลื่อนลง"), ("moves to the left", "เลื่อนไปทางซ้าย"), ("gets bigger", "ใหญ่ขึ้น")],
      "Breathing out: the diaphragm relaxes and moves up.", "หายใจออก: กะบังลมคลายตัวและเลื่อนขึ้น", S2),
    B("Why should we not wear very tight clothes?", "ทำไมไม่ควรสวมเสื้อผ้าที่รัดแน่นมาก", [("the lungs cannot expand fully", "ปอดขยายตัวได้ไม่เต็มที่"), ("they are too warm", "ร้อนเกินไป"), ("they cost a lot", "ราคาแพง"), ("they are hard to wash", "ซักยาก")],
      "Tight clothes mean the lungs cannot expand fully, so we get less oxygen.", "เสื้อผ้ารัดแน่นทำให้ปอดขยายตัวได้ไม่เต็มที่ จึงได้รับออกซิเจนน้อยลง", S2),
    B("Tuberculosis (TB) is a disease of the…", "วัณโรคเป็นโรคของ…", [("respiratory system", "ระบบหายใจ"), ("reproductive system", "ระบบสืบพันธุ์"), ("teeth", "ฟัน"), ("eyes", "ตา")],
      "Tuberculosis is a disease of the respiratory system, so stay away from people who have it.", "วัณโรคเป็นโรคของระบบหายใจ จึงควรอยู่ห่างจากผู้ป่วย", S2),
    B("Which heart chamber receives used blood from the body?", "ห้องหัวใจใดรับเลือดที่ใช้แล้วจากร่างกาย", [("right atrium", "ห้องบนขวา"), ("left atrium", "ห้องบนซ้าย"), ("left ventricle", "ห้องล่างซ้าย"), ("right ventricle", "ห้องล่างขวา")],
      "The right atrium receives used blood from every part of the body.", "ห้องบนขวารับเลือดที่ใช้แล้วจากทุกส่วนของร่างกาย", S3),
    B("Which heart chamber receives oxygen-rich blood from the lungs?", "ห้องหัวใจใดรับเลือดที่มีออกซิเจนมากจากปอด", [("left atrium", "ห้องบนซ้าย"), ("right atrium", "ห้องบนขวา"), ("right ventricle", "ห้องล่างขวา"), ("left ventricle", "ห้องล่างซ้าย")],
      "The left atrium receives oxygen-rich blood from the lungs.", "ห้องบนซ้ายรับเลือดที่มีออกซิเจนมากจากปอด", S3),
    B("The right ventricle pumps blood to the…", "ห้องล่างขวาสูบฉีดเลือดไปที่…", [("lungs", "ปอด"), ("brain", "สมอง"), ("legs", "ขา"), ("stomach", "กระเพาะอาหาร")],
      "The right ventricle pumps blood to the lungs to pick up oxygen.", "ห้องล่างขวาสูบฉีดเลือดไปที่ปอดเพื่อรับออกซิเจน", S3),
    B("The left ventricle pumps blood to every part of the body EXCEPT the…", "ห้องล่างซ้ายสูบฉีดเลือดไปทุกส่วนของร่างกาย ยกเว้น…", [("lungs", "ปอด"), ("brain", "สมอง"), ("hands", "มือ"), ("feet", "เท้า")],
      "The left ventricle supplies every part of the body except the lungs.", "ห้องล่างซ้ายส่งเลือดไปทุกส่วนของร่างกาย ยกเว้นปอด", S3),
    B("Arteries carry blood…", "หลอดเลือดแดงนำเลือด…", [("away from the heart", "ออกจากหัวใจ"), ("back to the heart", "กลับสู่หัวใจ"), ("into the lungs only", "เข้าสู่ปอดเท่านั้น"), ("out of the body", "ออกนอกร่างกาย")],
      "Arteries carry oxygen-rich blood away from the heart.", "หลอดเลือดแดงนำเลือดที่มีออกซิเจนมากออกจากหัวใจ", S3),
    B("Which blood vessels are the tiniest?", "หลอดเลือดใดเล็กที่สุด", [("capillaries", "หลอดเลือดฝอย"), ("arteries", "หลอดเลือดแดง"), ("veins", "หลอดเลือดดำ"), ("the trachea", "หลอดลม")],
      "Capillaries are the tiniest blood vessels.", "หลอดเลือดฝอยเป็นหลอดเลือดที่เล็กที่สุด", S3),
    B("Which are the most common blood cells?", "เซลล์เลือดชนิดใดมีจำนวนมากที่สุด", [("red blood cells", "เซลล์เม็ดเลือดแดง"), ("white blood cells", "เซลล์เม็ดเลือดขาว"), ("platelets", "เกล็ดเลือด"), ("sperm", "ตัวอสุจิ")],
      "Red blood cells are the most common blood cells.", "เซลล์เม็ดเลือดแดงมีจำนวนมากที่สุด", S3),
    B("White blood cells help us by…", "เซลล์เม็ดเลือดขาวช่วยเราโดย…", [("fighting germs", "ต่อสู้กับเชื้อโรค"), ("carrying oxygen", "นำออกซิเจน"), ("stopping bleeding", "หยุดเลือด"), ("making sperm", "สร้างตัวอสุจิ")],
      "White blood cells defend the body by fighting germs.", "เซลล์เม็ดเลือดขาวปกป้องร่างกายโดยต่อสู้กับเชื้อโรค", S3),
    B("Platelets help to…", "เกล็ดเลือดช่วย…", [("stop bleeding", "หยุดเลือด"), ("fight germs", "ต่อสู้กับเชื้อโรค"), ("carry oxygen", "นำออกซิเจน"), ("digest food", "ย่อยอาหาร")],
      "Platelets form clots that stop bleeding.", "เกล็ดเลือดทำให้เลือดแข็งตัวเพื่อหยุดเลือด", S3),
    B("How many hours should you sleep each day?", "ควรนอนหลับวันละกี่ชั่วโมง", [("at least 6 to 8 hours", "อย่างน้อย 6 ถึง 8 ชั่วโมง"), ("2 hours", "2 ชั่วโมง"), ("3 to 4 hours", "3 ถึง 4 ชั่วโมง"), ("15 hours", "15 ชั่วโมง")],
      "Sleep at least 6 to 8 hours a day.", "นอนหลับวันละอย่างน้อย 6 ถึง 8 ชั่วโมง", S3),
    B("Why is drinking water good for the circulatory system?", "ทำไมการดื่มน้ำจึงดีต่อระบบไหลเวียนเลือด", [("water is the main part of blood", "น้ำเป็นส่วนประกอบหลักของเลือด"), ("water has lots of fat", "น้ำมีไขมันมาก"), ("water makes us sleepy", "น้ำทำให้ง่วงนอน"), ("water stops the heart", "น้ำทำให้หัวใจหยุดเต้น")],
      "Water is the main part of blood, so drinking water helps circulation.", "น้ำเป็นส่วนประกอบหลักของเลือด การดื่มน้ำจึงช่วยการไหลเวียนเลือด", S3),
    B("The reproductive system starts working at…", "ระบบสืบพันธุ์เริ่มทำงานเมื่อ…", [("puberty", "วัยแรกรุ่น"), ("birth", "แรกเกิด"), ("age 3", "อายุ 3 ปี"), ("age 60", "อายุ 60 ปี")],
      "The reproductive system starts working at puberty.", "ระบบสืบพันธุ์เริ่มทำงานเมื่อถึงวัยแรกรุ่น", S4),
    B("Boys usually start making sperm at about what age?", "เด็กผู้ชายมักเริ่มสร้างตัวอสุจิเมื่ออายุประมาณเท่าไร", [("12 to 13", "12 ถึง 13 ปี"), ("5 to 6", "5 ถึง 6 ปี"), ("20 to 21", "20 ถึง 21 ปี"), ("8 to 9", "8 ถึง 9 ปี")],
      "Boys usually start making sperm at about 12 to 13 years old.", "เด็กผู้ชายมักเริ่มสร้างตัวอสุจิเมื่ออายุประมาณ 12 ถึง 13 ปี", S4),
    B("Which organ stores sperm?", "อวัยวะใดเก็บตัวอสุจิ", [("epididymis", "หลอดเก็บอสุจิ"), ("ovary", "รังไข่"), ("uterus", "มดลูก"), ("trachea", "หลอดลม")],
      "The epididymis stores sperm.", "หลอดเก็บอสุจิเก็บตัวอสุจิ", S4),
    B("Which is the female sex cell?", "ข้อใดเป็นเซลล์สืบพันธุ์เพศหญิง", [("egg cell", "เซลล์ไข่"), ("sperm", "ตัวอสุจิ"), ("platelet", "เกล็ดเลือด"), ("red blood cell", "เซลล์เม็ดเลือดแดง")],
      "The egg cell (ovum) is the female sex cell.", "เซลล์ไข่เป็นเซลล์สืบพันธุ์เพศหญิง", S4),
    B("During the menstrual phase…", "ในระยะมีประจำเดือน…", [("the lining of the uterus comes out as blood", "ผนังมดลูกหลุดลอกออกมาเป็นเลือด"), ("a baby is born", "ทารกคลอดออกมา"), ("the lungs expand", "ปอดขยายตัว"), ("sperm are made", "มีการสร้างตัวอสุจิ")],
      "In the menstrual phase, the lining of the uterus comes out as blood.", "ในระยะมีประจำเดือน ผนังมดลูกหลุดลอกออกมาเป็นเลือด", S4),
    B("During ovulation…", "ในระยะไข่ตก…", [("a ripe egg leaves the ovary", "ไข่ที่สุกแล้วออกจากรังไข่"), ("the period begins", "เริ่มมีประจำเดือน"), ("the heart stops", "หัวใจหยุดเต้น"), ("the egg is made in the uterus", "ไข่ถูกสร้างในมดลูก")],
      "At ovulation, a ripe egg leaves the ovary.", "เมื่อไข่ตก ไข่ที่สุกแล้วออกจากรังไข่", S4),
    B("Which is a good way to take care of the reproductive system?", "ข้อใดเป็นวิธีดูแลระบบสืบพันธุ์ที่ดี", [("wash and wear clean, dry underwear", "ล้างให้สะอาดและสวมชุดชั้นในที่สะอาดและแห้ง"), ("wear wet underwear", "สวมชุดชั้นในที่เปียก"), ("sleep only 3 hours", "นอนเพียง 3 ชั่วโมง"), ("never see a doctor", "ไม่ไปพบแพทย์เลย")],
      "Wash and wear clean, dry underwear to keep the area healthy.", "ล้างให้สะอาดและสวมชุดชั้นในที่สะอาดและแห้งเพื่อสุขภาพที่ดี", S4),
    B("Why is sleeping under a tree at night NOT a good idea?", "ทำไมการนอนใต้ต้นไม้ตอนกลางคืนจึงไม่ดี", [("trees give off carbon dioxide at night", "ตอนกลางคืนต้นไม้ปล่อยคาร์บอนไดออกไซด์"), ("trees make too much oxygen at night", "ตอนกลางคืนต้นไม้สร้างออกซิเจนมากเกินไป"), ("trees are too warm", "ต้นไม้อุ่นเกินไป"), ("trees are noisy", "ต้นไม้มีเสียงดัง")],
      "At night, trees give off carbon dioxide and do not make oxygen.", "ตอนกลางคืนต้นไม้ปล่อยคาร์บอนไดออกไซด์และไม่ได้สร้างออกซิเจน", "Activities · Book p.17"),
]

from checks import T  # noqa: E402
NAMES = {"Chapter 1: Body Systems": "บทที่ 1: ระบบร่างกาย", "Start": "เริ่มต้น",
         "Respiratory System": "ระบบหายใจ", "Breathing": "การหายใจ",
         "Circulatory System": "ระบบไหลเวียนเลือด", "Heart and Blood": "หัวใจและเลือด",
         "Reproductive System": "ระบบสืบพันธุ์", "Growing Up": "การเติบโต",
         "Chapter 1 Activities": "กิจกรรมท้ายบทที่ 1", "Activities": "กิจกรรม", "Ourselves": "ตัวเรา"}
for en, th in NAMES.items():
    T(en, th)

build(U, "Ourselves", "Book p.1 to 17", [opener, breathing, heart, growing, activities], bank)
