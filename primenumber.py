#include <iostream>
#include <cmath>
using namespace std;
bool isPrime(int n) {
    if (n <= 1)
        return false;  // 0 and 1 are not prime
    for (int i = 2; i <= sqrt(n); i++) {
        if (n % i == 0)
            return false;  // Found a divisor, not prime
    }
    return true;  // No divisors found, it's prime
}
int main() {
    int num;
    cout << "Enter a number: ";
    cin >> num;
 if (isPrime(num))
        cout << num << " is a prime number." << endl;
    else
        cout << num << " is not a prime number." << endl;
 return 0;
}
