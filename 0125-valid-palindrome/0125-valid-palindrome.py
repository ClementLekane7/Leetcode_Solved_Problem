class Solution:
    def isPalindrome(self, s: str) -> bool:
        table_char = []
        for char in s:
            if not (65 <= ord(char) <= 64 + 26 or 97 <= ord(char) <= 96 + 26 or 48 <= ord(char) <= 57):
                continue
            else:
                if (65 <= ord(char) <= 65 + 26):
                    table_char.append(chr(ord(char) + 32))
                    continue
                table_char.append(chr(ord(char)))
        length = len(table_char)
        print(table_char)
        for i in range(length):
            if(table_char[i] != table_char[length - 1 - i]):
                return False
        return True
