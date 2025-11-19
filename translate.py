from deep_translator import GoogleTranslator

til  = input("Qaysi tilada tarjima qilinsin(masalan: uz,en,ru): ")
tarjima_tili = input("Qaysi tilga tarjima qilinsin? (masalan: uz,en,ru): ")
matn = input("Tarjima qilinadigan matinni kiriting: ")
tarjim  = GoogleTranslator(source=til, target=tarjima_tili).translate(text=matn)
print("\n Tarjima natijasi ")
print("Asl matn:", matn)
print("Tarjima:", tarjim)