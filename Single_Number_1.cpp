#include <iostream>
using namespace std;

int main()
{
	int n;
	cin >> n;

	int single = 0;
	for (int i = 0; i < n; i++)
	{
		int number;
		cin >> number;
		single ^= number;
	}

	cout << single;
	return 0;
}
