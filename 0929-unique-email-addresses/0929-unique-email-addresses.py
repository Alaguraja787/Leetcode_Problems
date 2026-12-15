class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        seen  = set()
        for i in emails:
            name, domain = i.split("@")
            temp = name.split("+")[0].replace(".", "")
            seen.add(temp+"@"+domain)
        return len(seen)
        