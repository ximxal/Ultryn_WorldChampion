import novapi
from mbuild.encoder_motor import encoder_motor_class
from mbuild import gamepad
from mbuild import power_expand_board
from mbuild.smartservo import smartservo_class
from mbuild.ranging_sensor import ranging_sensor_class
from mbuild import power_manage_module
import time

back_ranging = ranging_sensor_class("PORT2", "INDEX2")

class CONTROL: 
    
    def __init__(self):
        self.upper_left_motor_wheel = encoder_motor_class("M5", "INDEX1")
        self.upper_right_motor_wheel = encoder_motor_class("M2", "INDEX1")
        self.lower_left_motor_wheel = encoder_motor_class("M3", "INDEX1")
        self.lower_right_motor_wheel = encoder_motor_class("M4", "INDEX1")

    def set_motor_speed(self, ul, ur, ll, lr):
        self.upper_left_motor_wheel.set_power(ul) 
        self.upper_right_motor_wheel.set_power(-ur * 0.8) #หลังขวา
        self.lower_left_motor_wheel.set_power(-ll) #หน้าขวา
        self.lower_right_motor_wheel.set_power(-lr) #หลังซ้าย
    def control_system(self):
        lx = gamepad.get_joystick("Lx") * 1
        ly = gamepad.get_joystick("Ly") * 1
        rx = gamepad.get_joystick("Rx") * 1

        ul = ly - lx - rx
        ur = ly - lx + rx
        ll = ly + lx + rx
        lr = ly + lx - rx

        self.set_motor_speed(ul, ur, ll, lr)
        
    def move_forward(self):
        p = 100 * 1
        self.set_motor_speed(p, p, p, p)

    def move_forward_mid(self):
        self.set_motor_speed(60, 60, 60 * 1.3, 60)
          
    def move_forward_slow(self):
        self.set_motor_speed(60, 60, 60 * 1.3, 60)

    def move_forward_slow_setzero(self):
        self.set_motor_speed(30, 30, 30 * 1.3, 30)

    def move_feeding(self):
        self.set_motor_speed(35, 35, 35 * 1.3, 35)
    
    def move_forward__super_slow(self):
        self.set_motor_speed(20, 20, 20 * 1.3, 20)

    def move_backward(self):
        self.set_motor_speed(-60, -60, -60 * 1.3, -60)

    def move_backward_slow(self):
        self.set_motor_speed(-40, -40, -40 * 1.3, -40)

    def slide_right(self):
        self.set_motor_speed(80, 80, -80, -80)

    def slide_left(self):
        self.set_motor_speed(-90, -80, 80, 100)

    def turn_right(self):
        self.set_motor_speed(100, -100, -100, 100)

    def turn_left(self):
        self.set_motor_speed(-100, 100, 100, -100)

    def turn_right_feeding(self):
        self.set_motor_speed(35, -35, -35, 35)

    def turn_left_feeding(self):
        self.set_motor_speed(-35, 35, 35, -35)

    def move_forward_feeding(self):
        self.set_motor_speed(20, 20, 20 * 1.3, 20)
        
    def stop_motor(self):
        self.set_motor_speed(0, 0, 0, 0)

    def block_attack_auto(self):
        power_expand_board.set_power("DC5", -100)

        
class manual:
    
    def __init__(self):
        self.plus_pressed = False
        self.menu_pressed = False
        self.BRL1 = False
        self.BRL2 = False
        
        self.under_convey = "DC4"
        self.under2_convey = "DC2"
        self.mid_convey = "DC1"
        self.top_convey = "DC3"

        self.servo_c = 0
        
        self.angles = [
            45, 60, 75
        ]
        self.index = 0
        self.current_angle = 0

        
        self.servo = smartservo_class("M1", "INDEX1")

        self.lift_motor = "DC6"
        self.gripper_dc = "DC8"

        self.lift_off = -15

        self.block_state = 0 
        self.r2_pressed = False

        self.Gripper = 0
        self.n4_pressed = False
        self.l2_pressed = False
        self.gripper_timer = 0
        self.con = CONTROL()
        
        

    def feeding_system(self):
        dc_speed = 100
        r1 = gamepad.is_key_pressed("R1")
        n2 = gamepad.is_key_pressed("N2")
        l1 = gamepad.is_key_pressed("L1")
        power = power_expand_board

        if r1:
            power.set_power(self.under_convey, -dc_speed)
            power.set_power(self.under2_convey, -dc_speed)
            power.set_power(self.mid_convey, -dc_speed)
            power.set_power(self.top_convey, dc_speed)
        elif n2:
            power.set_power(self.under_convey, -dc_speed)
            power.set_power(self.under2_convey, -dc_speed)
            power.set_power(self.mid_convey, -dc_speed)
            power.set_power(self.top_convey, 0)

        elif l1:
            power.set_power(self.under_convey, dc_speed)
            power.set_power(self.under2_convey, dc_speed)
            power.set_power(self.mid_convey, dc_speed)
            power.set_power(self.top_convey, -dc_speed)
        else:
            power.stop(self.under_convey)
            power.stop(self.under2_convey)
            power.stop(self.mid_convey)
            power.stop(self.top_convey)
    
    def brushless_system(self):
        if gamepad.is_key_pressed("+") and not self.plus_pressed:
            self.BRL1 = not self.BRL1
            self.BRL2 = False
            power_expand_board.set_power("BL1", 100 if self.BRL1 else 0)
            power_expand_board.set_power("BL2", 100)
            self.plus_pressed = True
        elif not gamepad.is_key_pressed("+"):
            self.plus_pressed = False

        if gamepad.is_key_pressed("≡") and not self.menu_pressed:
            self.BRL2 = not self.BRL2
            self.BRL1 = False
            if self.BRL2:
                power_expand_board.set_power("BL1", 100)
                power_expand_board.set_power("BL2", 100)
            else:
                power_expand_board.set_power("BL1", 0)
                power_expand_board.set_power("BL2", 0)
            self.menu_pressed = True
        elif not gamepad.is_key_pressed("≡"):
            self.menu_pressed = False
            
    def servo_system(self):
        if novapi.timer() > 0.1:

            if gamepad.is_key_pressed("Up"):
                self.servo.move_to(-13, 50)
                novapi.reset_timer()

            elif gamepad.is_key_pressed("Down"):
                self.servo.move_to(-9.5, 50)
                novapi.reset_timer()
                
            elif gamepad.is_key_pressed("R_Thumb"):

                self.servo.move(-5, 50) 
                novapi.reset_timer()
                    
            elif gamepad.is_key_pressed("L_Thumb"):

                self.servo.move(5, 50)
                novapi.reset_timer()

    def lift_system(self):
        powers = power_expand_board

        if gamepad.is_key_pressed("N3"):

            powers.set_power("DC6", 100)

        elif gamepad.is_key_pressed("N1"):

            powers.set_power("DC6", -100)
        else:

            powers.set_power("DC6", -15)

    def gripper_system(self):
        powers = power_expand_board

        if gamepad.is_key_pressed("N4") and not self.n4_pressed:
            self.n4_pressed = True

            if self.Gripper == 0:
                powers.set_power("DC8", 100)
                self.Gripper = 1
            else:
                self.con.stop_motor()
                powers.set_power("DC8", -100)
                time.sleep(0.45)
                powers.set_power("DC8", 0)
                self.Gripper = 0

        if not gamepad.is_key_pressed("N4"):
            self.n4_pressed = False

    def gripper_push_system(self):
        powers = power_expand_board

        if gamepad.is_key_pressed("L2"):

            if self.Gripper == 1:
                self.con.stop_motor()
                powers.set_power("DC8", -100)
                time.sleep(0.225)
                powers.set_power("DC7", -97)
                time.sleep(0.12)
                powers.set_power("DC8", 0)
                powers.set_power("DC7", 97)
                time.sleep(0.425)
                powers.set_power("DC7", 0)
                self.Gripper = 0
            else:
                self.Gripper = 0

        if not gamepad.is_key_pressed("L2"):
            self.l2_pressed = False


    def block_attack(self):

        if gamepad.is_key_pressed("R2") and not self.r2_pressed:
            self.block_state = (self.block_state + 1) % 3
            self.r2_pressed = True

        elif not gamepad.is_key_pressed("R2"):
            self.r2_pressed = False

        if self.block_state == 1:
            power_expand_board.set_power("DC5", -100)
        elif self.block_state == 2:
            power_expand_board.set_power("DC5", 100)
        else:
            power_expand_board.set_power("DC5", 0)

    def manual_use_auto(self):
        if gamepad.is_key_pressed("L2"):
            robot.handle_automatic_stage()


class automatic:
    def __init__(self):
        self.control = CONTROL()
        
    def move_forward_until(self, distance, power=80):
        while back_ranging.get_distance() < distance:
            self.control.move_forward(power)
            time.sleep(0.02)


    def move_forward_slow(self, distance, power=80):
        while back_ranging.get_distance() < distance:
            d = back_ranging.get_distance()
            if distance - d < 10:
                self.control.move_forward_slow(power)
            else:
                self.control.move_forward(power)
                
        self.control.stop_motor()

auto = automatic()

class ULTYRN:

    def __init__(self):
        self.movement = CONTROL()
        self.manual_system = manual()
        self.auto = automatic()
        
    def handle_manual_stage(self):
        self.manual_system.gripper_system()
        self.manual_system.gripper_push_system()
        self.movement.control_system()
        self.manual_system.feeding_system()
        self.manual_system.brushless_system()
        self.manual_system.servo_system()
        self.manual_system.lift_system()
        self.manual_system.block_attack()
        
    def handle_automatic_stage(self):
        self.movement.slide_left()
        time.sleep(5)

    def handle_automatic_stage_right_kill_mavenx(self):
        self.movement.block_attack_auto()
        self.movement.move_forward()
        time.sleep(1.2)
        self.movement.stop_motor()
        time.sleep(0.25)
        self.movement.move_forward_slow()
        time.sleep(4)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.3)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.4)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_left()
        time.sleep(0.1)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_backward()
        time.sleep(1.3)
        self.movement.move_backward_slow()
        time.sleep(0.3)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_forward_mid()
        time.sleep(0.82)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_left()
        time.sleep(0.5)
        self.movement.move_backward_slow()
        time.sleep(2)
        power_expand_board.set_power("DC4", -100)
        power_expand_board.set_power("DC2", -100)
        power_expand_board.set_power("DC1", -100)
        self.movement.move_feeding()
        time.sleep(0.9)
        self.movement.turn_right_feeding()
        time.sleep(0.8)
        self.movement.turn_left_feeding()
        time.sleep(1.6)
        self.movement.turn_right_feeding()
        time.sleep(0.8)
        self.movement.move_feeding()
        time.sleep(0.4)
        self.movement.turn_right_feeding()
        time.sleep(0.8)
        self.movement.turn_left_feeding()
        time.sleep(1.6)
        self.movement.turn_right_feeding()
        time.sleep(0.8)
        self.movement.move_feeding()
        time.sleep(0.4)
        self.movement.turn_right_feeding()
        time.sleep(0.8)
        self.movement.turn_left_feeding()
        time.sleep(1.6)
        self.movement.turn_right_feeding()
        time.sleep(0.8)
        self.movement.move_feeding()
        time.sleep(0.4)
        self.movement.stop_motor()
        time.sleep(0.1)

    def handle_automatic_stage_right_final_safe(self):
        self.movement.block_attack_auto()
        self.movement.move_forward()
        time.sleep(1.2)
        self.movement.stop_motor()
        time.sleep(0.25)
        self.movement.move_forward_slow()
        time.sleep(4)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.3)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.4)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_left()
        time.sleep(0.1)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_backward()
        time.sleep(1.3)
        self.movement.move_backward_slow()
        time.sleep(0.3)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_forward_mid()
        time.sleep(0.5)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_left()
        time.sleep(0.5)
        self.movement.stop_motor()
        time.sleep(0.1)
        

    def handle_automatic_stage_left(self):
        self.movement.block_attack_auto()
        self.movement.move_forward()
        time.sleep(1)
        self.movement.move_forward__super_slow()
        time.sleep(0.8)
        self.movement.stop_motor()
        time.sleep(0.1) 
        self.movement.move_backward()
        time.sleep(0.5)

    def handle_automatic_stage_right_thailand(self):
        self.movement.block_attack_auto()
        self.movement.move_forward()
        time.sleep(1.2)
        self.movement.stop_motor()
        time.sleep(0.25)
        self.movement.move_forward_slow()
        time.sleep(5)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.3)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.4)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_left()
        time.sleep(0.2)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_right()
        time.sleep(0.25)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_left()
        time.sleep(0.1)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_backward()
        time.sleep(1.8)
        self.movement.move_backward_slow()
        time.sleep(0.3)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_forward_mid()
        time.sleep(0.6)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_left()
        time.sleep(0.5)
        self.movement.stop_motor()
        time.sleep(0.1)

    def handle_automatic_stage_right_kill_kfenglain(self):
        self.movement.block_attack_auto()
        self.movement.move_forward()
        time.sleep(1.3)
        self.movement.stop_motor()
        time.sleep(0.25)
        self.movement.move_forward_slow()
        time.sleep(5)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.3)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.4)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_left()
        time.sleep(0.2)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_right()
        time.sleep(0.25)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.3)
        self.movement.slide_right()
        time.sleep(0.25)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.3)
        self.movement.slide_left
        time.sleep(0.25)
        self.movement.move_forward_slow_setzero()
        time.sleep(0.3)
        self.movement.turn_left()
        time.sleep(0.1)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_backward()
        time.sleep(1.8)
        self.movement.move_backward_slow()
        time.sleep(0.3)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.move_forward_mid()
        time.sleep(0.6)
        self.movement.stop_motor()
        time.sleep(0.1)
        self.movement.turn_left()
        time.sleep(0.5)
        self.movement.stop_motor()
        time.sleep(0.1)

robot = ULTYRN()

while True:
    if power_manage_module.is_auto_mode():
        robot.handle_automatic_stage_right_kfenglain()
        while power_manage_module.is_auto_mode():
            pass
    else:
        robot.handle_manual_stage()
