#include <iostream>
using namespace std;

int main()
{
    int sayi;
    int toplam= 0;
    double ortalama;

    cout << "5 sayi giriniz: " << endl;
      
    for (int i = 1 ; i <= 5; i++) {
        cout << i << ". sayi:";
        cin >> sayi;
        toplam += sayi;
 }
    ortalama = toplam / 5.0;

    cout << " toplam:   " << toplam << endl;
    cout <<" \nortalama:   "  << ortalama << endl;


 return 0 ; 

}
