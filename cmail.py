import smtplib  #to send email from one mail another
from email.message import EmailMessage #module used to create email template
def send_mail(to,subject,body):
    server=smtplib.SMTP_SSL('smtp.gmail.com',465) #creating server object for gmail
    server.login('saisuryarajanala63@gmail@gmail.com','cahu yvkk yhmy ybvi') #login to gmail
    msg=EmailMessage()
    msg['FROM']='saisuryarajanala63@gmail@gmail.com'
    msg['TO']=to
    msg['SUBJECT']=subject
    msg.set_content(body)
    server.send_message(msg)
    server.close()