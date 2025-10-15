print('=======')
print('Nomor 1')
print('=======')

cth_int = 1
print(cth_int)
print(type(cth_int))
print()

cth_float = 2.5
print(cth_float)
print(type(cth_float))
print()

cth_str = 'Hello World!'
print(cth_str)
print(type(cth_str))
print()

cth_list = [1,2,3,4,5]
print(cth_list)
print(type(cth_list))

print()
print()



print('=======')
print('Nomor 2')
print('=======')

belanja = ['beras', 'minyak', 'telur']
print('a. ', belanja, '<== Sebelum Append')
print()

belanja.append('gula')
belanja.append('kopi')
print('b. ', belanja, '<== Setelah Append')
print()

print('c. Perulangan :')
for x in belanja :
    print(x)

print()
print()



print('=======')
print('Nomor 3')
print('=======')

dictionary = {'beras':12000, 'minyak':17000, 'telur':24000, 'gula':15000, 'kopi':20000}
total = sum(dictionary.values())
for x in dictionary.values() :
    print(x)
print('Total Harga : Rp.', total)

print()
print()



print('=======')
print('Nomor 4')
print('=======')

def fungsi(p,l,t) :
    kel = 2*(p+l)
    luas = p*l*t
    return kel,luas
print('(Keliling, Luas) = ', fungsi(9,17,20))

print()
print()


 
print('=======')
print('Nomor 5')
print('=======')
umur = int(input('Masukkan Umur : '))
if umur <= 13 :
    print('Anda masuk dalam kategori Anak-Anak')
elif umur <= 24 :
    print('Anda masuk dalam kategori Remaja')
elif umur <= 49 :
    print('Anda masuk dalam kategori Dewasa')
elif umur >= 50 :
    print('Anda masuk dalam kategori Lansia')