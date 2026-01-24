import pywhatkit as kit

# Send message instantly
kit.sendwhatmsg_instantly("+923438900833", "Hello from Python!")

# Or schedule a message (hour, minute in 24-hr format)
kit.sendwhatmsg("+923335165942", "Hi, this is a test!", 22, 18)

