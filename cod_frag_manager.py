kills = 20
deaths = 28
eliminations = 18
assists = 10
redeploys = 15

class manager:
    def __init__(self):
        self.k = kills
        self.d = deaths
        self.elim = eliminations
        self.ass = assists # :)
        self.redep = redeploys



    def kills(self):
        return f"Kills: {self.k}"

    def deaths(self):
        return f"Deaths: {self.d}"

    def eliminations(self):
        return f"Eliminations: {self.elim}"

    def assists(self):
        return f"Assists: {self.ass}"

    def redeploys(self):
        return f"Redeploys: {self.redep}"

    def kd_ratio(self):
        ratio = self.k / self.d
        if self.k > self.d:
            # Calculate the percentage difference
            difference = self.k - self.d
            percentage = (difference / self.d) * 100
            comparison = f"Kills are greater than deaths by {int(percentage)}%."
        elif self.k < self.d:
            difference = self.d - self.k
            percentage = (difference / self.d) * 100
            comparison = f"Kills are less than deaths by {int(percentage)}%."
        else:
            comparison = "Kills and deaths are equal."
        return f"KD Ratio: {ratio:.2f} ({comparison})"

    def ed_ratio(self):
        ratio = self.elim / self.d
        if self.d > self.elim:
            difference = self.d - self.elim
            percentage = (difference / self.d) * 100
            comparison = f"Eliminations are less than deaths by {int(percentage)}%."
        elif self.elim > self.d:
            difference = self.elim - self.d
            percentage = (difference / self.elim) * 100
            comparison = f"Eliminations are greater than deaths by {int(percentage):.1f}%."
        else:
            comparison = "Eliminations and deaths are equal."
        return f"ED Ratio: {ratio:.2f} ({comparison})"

    def assists_and_redeploys(self):
        if self.ass > self.redep:
            difference = self.ass - self.redep
            percentage = (difference / self.redep) * 100
            return f"Assists are greater than redeploys by {int(percentage)}%."
        elif self.ass < self.redep:
            difference = self.redep - self.ass
            percentage = (difference / self.redep) * 100
            return f"Assists are less than redeploys by {int(percentage)}%."
        else:
            return "Assists and redeploys are equal."

    def deaths_and_eliminations(self):
        if self.d > self.elim:
            difference = self.d - self.elim
            percentage = (difference / self.d) * 100
            return f"Deaths are greater than eliminations by {int(percentage)}%."
        elif self.d < self.elim:
            difference = self.elim - self.d
            percentage = (difference / self.elim) * 100
            return f"Deaths are less than eliminations by {int(percentage)}%."
        else:
            return "Deaths and eliminations are equal."

man = manager()
print(man.kills())
print(man.deaths())
print(man.eliminations())
print(man.assists())
print(man.redeploys())
print("-" * 20)
print(man.kd_ratio())
print(man.ed_ratio())
print(man.assists_and_redeploys())
print(man.deaths_and_eliminations())