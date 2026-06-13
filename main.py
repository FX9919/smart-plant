# Smart Plant Monitoring System
# Name: فاطمة سعيد الهاشم
# Class: اولى /2  
LIGHT = 0 # قيمة الضوء
def on_button_pressed_a(): # يتم فحص حالة النبة  
    if LIGHT < 50: # اذا كانت قيمة الضوء اقل من 50
        basic.show_string("WATER") # اذا كانت اقل تظهرا العباره التي تدل على الاحتياج
        basic.show_icon(IconNames.SAD) # اظهار وجه حزين
    else:
        basic.show_string("OK") # اذا كانت قيمة الضوء مناسبه تظره هذي العباره
        basic.show_icon(IconNames.HAPPY) # وجه سعيد
input.on_button_pressed(Button.A, on_button_pressed_a) 

def on_button_pressed_b(): # يعرض مستوى الضوء عند الضغط على الزر
    basic.show_string("LIGHT")
    basic.show_number(LIGHT)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_forever(): # تعمل باستمرار لتحديث حالة او قمية الضوء
    global LIGHT # قراءة حاله الضوء و تخزينها 
    LIGHT = input.light_level()
basic.forever(on_forever) # تشغيل ال لوب بشكل دائم