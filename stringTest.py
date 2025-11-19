from Controller import Controller


data = "        hello" \
"         how" \
"           are " \
"\r\r\r"\
"you" \
"\n\n\n"\
"   spaces     " \
"returns\r\nagain\r\r\n\nand \r\r\r\r\n\n\n\n\n again        "

controller = Controller()

print(controller.dataReceived(data))
