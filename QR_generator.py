import qrcode
links=input("Enter the link you want to converter into qr code: ")
username=input("Enter the Name for qr code to save: ")
qr=qrcode.QRCode(box_size=20,border=8)
qr.add_data(links)
image=qr.make_image(fill_color="black",back_color="white")
image.save(username)
print("QR code saved successfully")