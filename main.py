class Kasr:
    def __init__(self,surat,maxraj):
        self.surat = surat
        self.maxraj = maxraj
    def chiqar(self):
            print(self.surat,"/",self.maxraj)

    def qoshish(self,boshqa):
                yangi_surat = self.surat * boshqa.maxraj + boshqa.surat * self.maxraj
                yangi_maxraj = self.maxraj * boshqa.maxraj
                return Kasr(yangi_surat,yangi_maxraj)

k1 = Kasr(1,2)
k2 = Kasr(1,3)

k1.chiqar()
k2.chiqar()

natija = k1.qoshish(k2)
natija.chiqar()
