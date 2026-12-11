


# 3983. Subsequence After One Replacement


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        source_length = len(s)
        target_length = len(t)

        if source_length > target_length:
            return False

        # prefix_position[i] is the earliest index in t that matches s[i]
        # after matching s[:i] as early as possible.
        prefix_position = [target_length] * source_length
        target_index = 0

        for source_index in range(source_length):
            while target_index < target_length and t[target_index] != s[source_index]:
                target_index += 1

            prefix_position[source_index] = target_index

            if target_index < target_length:
                target_index += 1

        # Match the suffix as late as possible while scanning from the right.
        suffix_position = target_length
        scan_index = target_length - 1

        for source_index in range(source_length - 1, -1, -1):
            prefix_end = -1 if source_index == 0 else prefix_position[source_index - 1]

            # A free position between the prefix and suffix matches can
            # host the replaced character.
            if prefix_end + 1 < suffix_position:
                return True

            while scan_index >= 0 and t[scan_index] != s[source_index]:
                scan_index -= 1

            if scan_index < 0:
                return False

            suffix_position = scan_index
            scan_index -= 1

        return False