import pygame
import time


class PS4Controller:
    def __init__(self, max_speed, max_angular, enable_button=9, deadzone=0.1):
        self.max_speed = max_speed
        self.max_angular = max_angular
        self.enable_button = enable_button
        self.deadzone = deadzone

        self.joystick = None
        self._init_pygame()

    def _init_pygame(self):
        pygame.init()
        pygame.joystick.init()

        if pygame.joystick.get_count() == 0:
            raise RuntimeError("No controller detected.")

        self.joystick = pygame.joystick.Joystick(0)
        self.joystick.init()

        print(f"Using Controller: {self.joystick.get_name()}")

    def read(self):
        """讀取控制器輸入，回傳 (linear_velocity, angular_velocity)"""

        pygame.event.pump()

        button_pressed = self.joystick.get_button(self.enable_button)

        linear_velocity = 0.0
        angular_velocity = 0.0

        if button_pressed:
            move_input = -self.joystick.get_axis(1)
            turn_input = self.joystick.get_axis(0)

            if abs(move_input) >= self.deadzone:
                linear_velocity = move_input * self.max_speed

            if abs(turn_input) >= self.deadzone:
                angular_velocity = -turn_input * self.max_angular

        return linear_velocity, angular_velocity, button_pressed

    def close(self):
        pygame.quit()



if __name__ == "__main__":
    max_speed = float(input("Enter maximum speed (m/s): "))
    max_angular = float(input("Enter maximum angular speed (deg/s): "))

    controller = PS4Controller(max_speed, max_angular, enable_button=9, deadzone=0.1)

    try:
        while True:
            linear, angular, enabled = controller.read()

            print(f"Enable: {enabled} | "
                  f"Speed: {linear:.2f} | Angular: {angular:.2f}")

            time.sleep(0.01)

    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        controller.close()