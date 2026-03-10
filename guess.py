#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main()
{
    int number, guess;

    srand(time(0));             
    number = rand() % 50 + 1;    

    printf("Guess the number (1-50): ");

    while(1)
    {
        scanf("%d", &guess);

        if(guess == number)
        {
            printf("Correct! You guessed it.\n");
            break;
        }
        else if(guess < number)
        {
            printf("Too low! Take more guesses. \n");
        }
        else
        {
            printf("Too high!\n");
        }
    }

    return 0;
}