import collections

def word_stats(word: str):
  word_length = len(word)
  letters_counter = collections.Counter(word.lower())
  letters_counter_copy = letters_counter.copy()

  unique_words = set()

  for x in letters_counter:
    if letters_counter[x] == 1:
      unique_words.add(x)

  print(f"Word's lenght: {word_length}")
  print(f"Letters counter: {letters_counter}")
  print(f"Unique letters: {unique_words}")
  print("")
  print("Top 3 most common letters:")
  for x in letters_counter.most_common(3):
    print(f"Letter: {x[0]} - times: {x[1]}")


    









word_stats("Abracadabra")