def primo(n):
    if n < 2:
        return False

    for i in range (2, n-1):
        if n % i == 0:
            return False

    return True

print(primo(7))
print(primo(9))
print(primo(2))
print(primo(1))
