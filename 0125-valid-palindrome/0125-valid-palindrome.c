#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

bool isPalindrome(char* s) {
    int n = strlen(s);
    // Allocation dynamique pour stocker les caractères filtrés
    char* table_char = (char*)malloc((n + 1) * sizeof(char));
    int length = 0;

    for (int i = 0; i < n; i++) {
        char c = s[i];
        // Vérifie si c'est une majuscule (65-90), minuscule (97-122) ou chiffre (48-57)
        if (!((c >= 65 && c <= 90) || (c >= 97 && c <= 122) || (c >= 48 && c <= 57))) {
            continue;
        } else {
            // Convertit en minuscule si majuscule (65 <= c <= 90)
            if (c >= 65 && c <= 90) {
                table_char[length++] = c + 32;
                continue;
            }
            table_char[length++] = c;
        }
    }
    table_char[length] = '\0'; // Fin de chaîne

    // Vérification du palindrome
    for (int i = 0; i < length / 2; i++) {
        if (table_char[i] != table_char[length - 1 - i]) {
            free(table_char); // Toujours libérer la mémoire avant de quitter
            return false;
        }
    }

    free(table_char);
    return true;
}