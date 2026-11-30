frase = input("Introdueix una frase: ")
freq = {}

for paraula in frase.lower().split():
	paraula = paraula.strip(".,;:!?")
	if paraula:
		freq[paraula] = freq.get(paraula, 0) + 1

print(freq)

if freq:
	print("Paraula més freqüent:", max(freq, key=freq.get))
