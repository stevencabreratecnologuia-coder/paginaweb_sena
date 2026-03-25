libros={}

t=str(input("Dame el titulo del libro que escogiste:"))
a=str(input("Dame el autor de el lirbo que escogiste: "))
año=str(input("Dame el año de publicacion del libro: "))
numero_de_páginas = int(input("Dame el numero de paginas que tiene el libro que escogiste"))

libros[t]=t
libros[a]=a
libros[año]=año
libros[numero_de_páginas]=numero_de_páginas

for claves,valor in libros.items():
    print(claves, ":", valor)

libros.update{
    
}




