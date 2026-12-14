# import tkinter as tk
# janela = tk.Tk()
# label = tk.Label(janela, text="vou ser o melhor programador do mundo")
# janela.geometry("400x300")
# label.pack()
# janela.mainloop()

# pip install qrcode[pil]







# import qrcode
# link = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
# qr = qrcode.QRCode(box_size=13)
# qr.add_data(link)
# qr.make(fit=True)

# img = qr.make_image()
# img.save("qr.png")

# print("Link: ", link)
# print("Modules:", len(qr.get_matrix()))
# print("QR saved: qr.png")

# import qrcode 
# qr = qrcode.QRCode(box_size=10, border=5)
# qr.add_data("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
# qr.make(fit=True)
# img =qr.make_image(fill_color="black", back_color="white")
# img.save("qr.png")
# print("qr code gerado com sucesso")
# print("arquivo salvo")

# idade = 18
# idade_tentativa = ""
# while idade_tentativa != idade:
#      idade_tentativa = int(input("digite sua idade: "))
#      if idade_tentativa >= idade:
#           print("idade correta, acesso permitido")
#      else:
#           print("idade incorreta, acesso" )

# nota1= int(input("digite a nota da prova 1: "))
# nota2= int(input("digite a nota da prova 2: "))
# media = (nota1 + nota2)/2
# print("sua media foi:", media)
# if (media>=9):
#     print("Nota muito boa")
# else:
#     if (media>=8):
#         print("Nota boa")
#     else:
#         if (media>=7):
#             print("nota media")
#         else:
#             if (media<=6):
#                 print("nota baixa