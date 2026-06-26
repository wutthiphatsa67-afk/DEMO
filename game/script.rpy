# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define f = Character("ฟ้าใส", color="#3a84be")
define k = Character("เคน", color="#e0840b")


# The game starts here.

label start:

    $ score = 0
    
    play music "Beautiful Days.mp3" fadeout 1
    scene bg school_hallway
    show fahsai normal

    f "สวัสดีค่ะอ้าย"
    k "เห้ย...ฟ้าใสอ๋อ?"
    f "ตาดำปี๋เลย ไม่ได้นอนหรอ"
    k "ไม่อ่ะ เปล่าเลย แค่..."
    f "แค่อะไรหรอ...?"
    k "เอาเป็นว่าเธอทำการบ้านเสร็จยังอ่ะ"
    f "เสร็จแล้ว ไม่ไหวแล้วอ้าาาาา!!!"
    k "ดีๆดีๆ เอาดีๆ..."
    f "เสร็จแล้ว เสร็จจริงๆ"
    k "โอเคร ถ้างั้นเดี๋ยวไปห้องเรียนกัน ฉันขอการบ้านเอามาลอกหน่อยนะ"
    f "อ่ะๆ ก็ได้ๆ เซ้าซี้จังเลยนะอ้าย"
    

label classroom:
    scene bg classroom
    show fahsai normal
    with dissolve
    
    k "เอาล่ะ...ฉันขอการบ้านหน่อยนะ"
    f "เอาไปเลยอ้าย"
    k "ขอบคุณมากๆเลยนะฟ้าใส"
    f "ไม่เป็นไรหรอกอ้าย"
    f "นี่ๆถามหน่อยสิ ว่านายว่างไหมตอนเที่ยง"
    menu:
        "ว่างสิ มีอะไรหรอ":
            $ score +=1
            jump classroom_c1
        "บ่ว่างคับ":
            jump classroom_c2
label classroom_c1:
    f "กำลังจะชวนไปกินข้าวด้วยกันอ่ะ"
    f "ไปกันนะอ้าย"
    k "อืม...ไปสิ"
    f "คิดว่านายจะไปกินร้านไหนดี"
    k "อืมมม..."
    menu:
        "โรงอาหารโรงเรียน":
            $ score +=1
            jump classroom_c1_1
        "ร้านบ้านพ่อมึงง่ะ":
            $ score -=1
            jump classroom_c1_2
    label classroom_c1_1:
        f "เย้ๆๆๆ!!!ไปกันๆ ขี้เกียจเดินไปไกลๆอ่ะ"
        k "ฮ๋าๆ เธอเนี่ยน้าา"
        label school_food_court:
            scene bg school_food_court
            show fahsai normal
            with dissolve
            f "จะสั่งข้าวว่าอะไรดี เราคิดบ่ออกอ่ะ"
            k "อืมม..."
            menu:
                "ข้าวมันหมา":
                    $ score -=1
                    jump school_food_court_1
                "หมาย่าง":
                    $ score -=1
                    jump school_food_court_2
                "ข้าวผัดหมa":
                    $ score +=1
                    jump school_food_court_3
            label school_food_court_1:
                f "อ้าย...ฉันไม่กินข้าวมันหมาอ่ะ"
                k "เอ๋...อ้าวหรอ งั้นก็ไม่เป็นไรนะ"
                f "เห้อ...เอาเป็นว่าฉันจะกินข้าวผัดหมูละกัน"
                k "โอเครๆ ฮ๋าๆ(true ending)"
            return
            label school_food_court_2:
                f "อ้าย..."
                k "what?"
                f "ไฮ๊ย๊าาاا!!!!!"
                k "แอ๊คคค!!!!(false ending)"
            return
            label school_food_court_3:
                f "bro..."
                k "เอ๋..."
                f "ไฮ๊ย๊าาا!!!!!"
                k "แอ๊คคค!!!!(good ending?)"
            return
    return
    label classroom_c1_2:
        f "..."
        f "บ้านแม่มึงง่ะ!!!"
        k "แอ๊คคค!!!!"
    return

label classroom_c2:
    f "อ้าว...ไม่ว่างหรอ"
    f "ตายซะ!!!" 
    k "แอ๊คคค!!!!"



    # This ends the game.

    return
