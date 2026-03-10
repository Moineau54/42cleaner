# 42cleaner

Have you ever forgotten to remove a `printf` function in your c project during the [piscine](https://42.fr/en/admissions/42-piscine/) or core curiculum at a [42 school](https://www.42network.org/about-us/mission/) ?

Fear no more !

This little tool comments it out for you.

## Instalation and setup

```shell
git clone https://github.com/Moineau54/42cleaner.git
cd 42cleaner/
chmod +x setup.sh
./setup.sh
```

## Example

Let's say we have a directory containing those files:
```shell
>> ls
test2.c  test.c
```

Here is this example, the two `.c` files contain this code:
```c
#include <stdio.h>
#include <unistd.h>

int	main(void)
{
	char 	*string_ = "Hello World!";
	int		index;

	index = 0;
	while (string_[index] != '\0')
	{
		write(1, string_[index], 1);
		index++;
	}
	printf("\n%s", string_);
}
```

Now run the command:

```shell
42cleaner
```

and the code in the two `.c` files will now be:
```c
#include <stdio.h>
#include <unistd.h>

int	main(void)
{
	char 	*string_ = "Hello World!";
	int		index;

	index = 0;
	while (string_[index] != '\0')
	{
		write(1, string_[index], 1);
		index++;
	}
	// printf("\n%s", string_);
}
```

## Warning
**Please use this tool with caution and avoid running it on files where it should not be run.**