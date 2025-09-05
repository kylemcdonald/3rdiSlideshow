from pyray import *
init_window(800, 450, "Hello")
while not window_should_close():
    begin_drawing()
    mouse = get_mouse_position()
    clear_background(WHITE)
    draw_text("Hello world", int(mouse.x), int(mouse.y), 20, VIOLET)
    end_drawing()
close_window()