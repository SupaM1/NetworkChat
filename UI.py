#Import libraries
from prompt_toolkit import Application
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import Layout, HSplit, Window, FormattedTextControl, WindowAlign
from prompt_toolkit.widgets import TextArea

#Create Sections
keys = KeyBindings()
title = Window(FormattedTextControl("NetworkChat"), height=1, align=WindowAlign.CENTER)
top = Window(height=1, char="=")
bottom = Window(height=1, char="-")
messages = TextArea(read_only=True)
typing = TextArea(height=1, multiline=False)

#Put sections together
screen = HSplit([top, title, bottom, messages, typing])
Layout(screen, focused_element=typing)

#Control + C = quit app
@keys.add("c-c")
def quit_app(event):
    event.app.exit()

#Putting EVERYthing together
Application(layout=Layout(screen, focused_element=typing), key_bindings=keys, full_screen=True).run()