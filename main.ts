//  Smart Plant Monitoring System
//  Name: فاطمة سعيد الهاشم
//  Class: اولى /2  
let LIGHT = 0
//  قيمة الضوء
//  وجه سعيد
input.onButtonPressed(Button.A, function on_button_pressed_a() {
    //  يتم فحص حالة النبة  
    if (LIGHT < 50) {
        //  اذا كانت قيمة الضوء اقل من 50
        basic.showString("WATER")
        //  اذا كانت اقل تظهرا العباره التي تدل على الاحتياج
        basic.showIcon(IconNames.Sad)
    } else {
        //  اظهار وجه حزين
        basic.showString("OK")
        //  اذا كانت قيمة الضوء مناسبه تظره هذي العباره
        basic.showIcon(IconNames.Happy)
    }
    
})
input.onButtonPressed(Button.B, function on_button_pressed_b() {
    //  يعرض مستوى الضوء عند الضغط على الزر
    basic.showString("LIGHT")
    basic.showNumber(LIGHT)
})
basic.forever(function on_forever() {
    //  تعمل باستمرار لتحديث حالة او قمية الضوء
    
    //  قراءة حاله الضوء و تخزينها 
    LIGHT = input.lightLevel()
})
