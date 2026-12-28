#Import libraries
from prompt_toolkit import Application
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import Layout, HSplit, Window, FormattedTextControl, WindowAlign, VSplit
from prompt_toolkit.widgets import TextArea

#Create Sections
keys = KeyBindings()
    #Heading
title = Window(FormattedTextControl("NetworkChat"), height=1, align=WindowAlign.CENTER)
top = Window(height=1, char="=")
bottom = Window(height=1, char="-")
messages = TextArea(read_only=True)
    #Compose Bar
typing = TextArea(height=1, multiline=False)
#TypingHeader
label = Window(FormattedTextControl("---- New Message: "), dont_extend_width=True)
dashes = Window(char="-")
divider = VSplit([label, dashes], height=1)


#Put sections together
screen = HSplit([top, title, bottom, messages, divider, typing])
Layout(screen, focused_element=typing)

#Control + C = quit app
@keys.add("c-c")
def quit_app(event):
    event.app.exit()

#Programming send button
def send_button(buffer):
    messages.text += f"You: {typing.text}\n"

typing.accept_handler = send_button

#Putting EVERYthing together
Application(layout=Layout(screen, focused_element=typing), key_bindings=keys, full_screen=True).run()
