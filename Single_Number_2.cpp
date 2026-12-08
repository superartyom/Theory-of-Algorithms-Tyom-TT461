#include <iostream>
using namespace std;

int main()
{
	int n;
	cin >> n;

	int* arr = new int[n];
	int xorAll = 0;
	for (int i = 0; i < n; i++)
	{
		cin >> arr[i];
		xorAll ^= arr[i];
	}

	int bit = 1;
	while ((xorAll & bit) == 0)
	{
		bit <<= 1;
	}

	int first = 0;
	int second = 0;
	for (int i = 0; i < n; i++)
	{
		if ((arr[i] & bit) == 0)
		{
			first ^= arr[i];
		}
		else
		{
			second ^= arr[i];
		}
	}

	cout << first << " " << second;
	delete[] arr;
	return 0;
}
