#Import libraries
from prompt_toolkit import Application
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import Layout, HSplit, Window, FormattedTextControl, WindowAlign, VSplit
from prompt_toolkit.widgets import TextArea
import socket
import sys
import threading

#Fetch Reciver variable from launcher.ps1
Receiver = sys.argv[1]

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
def listen():
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #Define the socket as listener
    listener.bind (("0.0.0.0",  5000)) #Reserve the port on my computer
    listener.listen() #listen for new messages

    while True:
        connection, address = listener.accept() #Establish the connection and get the details of it
        message = connection.recv(1024) #Listen for messages on the connection that was just established using the details just gathered

        #Fetch Device Name
        try:
            DeviceName = socket.gethostbyaddr(address[0])[0]
        except OSError:
            DeviceName = address[0]

        messages.text += f'{DeviceName}:{message.decode()}\n' #print the IP address and then a colon followed by the message (that has just been decoded)
        connection.close()
        app.invalidate()

#Programming send button
def send_button(buffer):
    message = typing.text
    Speaker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    Speaker.connect((Receiver, 5000))
    Speaker.sendall(message.encode()) 
    Speaker.close()
    messages.text += f"You: {typing.text}\n"
    

typing.accept_handler = send_button

#Putting EVERYthing together
app = Application(layout=Layout(screen, focused_element=typing), key_bindings=keys, full_screen=True)
threading.Thread(target=listen, daemon=True).start() #Start listening function
app.run()