class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # плавающее окно длины sub
        replacements: dict[str, set[str]] = {}
        k = len(mappings)

        # создаем множества для замен символов
        for i in range(k):
            if mappings[i][0] not in replacements:
                replacements[mappings[i][0]] = set()
            replacements[mappings[i][0]].add(mappings[i][1])

        # основной со скользящим окном
        n = len(s)
        sub_len = len(sub)
        
        for i in range(n - sub_len + 1):
            flag = True
            for j in range(sub_len):
                sub_char = sub[j]
                s_char = s[i + j]

                if sub_char != s_char and s_char not in replacements.get(sub_char, set()):
                    flag = False
                    break

            if flag:
                return True
        return False
