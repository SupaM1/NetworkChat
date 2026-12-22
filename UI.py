#Import libraries
from prompt_toolkit import Application
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import Layout, HSplit, Window, FormattedTextControl, WindowAlign

#Define Variables
keys = KeyBindings()
title = Window(FormattedTextControl("NetworkChat"), height=1, align=WindowAlign.CENTER)
#Add top line above Title
top = Window(height=1, char="=")
bottom = Window(height=1, char="-")
screen = HSplit([top, title, bottom])

#Control + C = quit app
@keys.add("c-c")
def quit_app(event):
    event.app.exit()

Application(layout=Layout(screen), key_bindings=keys, full_screen=True).run()