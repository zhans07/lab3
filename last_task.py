# Dictionary of movies

movies = [
{
"name": "Usual Suspects", 
"imdb": 7.0,
"category": "Thriller"
},
{
"name": "Hitman",
"imdb": 6.3,
"category": "Action"
},
{
"name": "Dark Knight",
"imdb": 9.0,
"category": "Adventure"
},
{
"name": "The Help",
"imdb": 8.0,
"category": "Drama"
},
{
"name": "The Choice",
"imdb": 6.2,
"category": "Romance"
},
{
"name": "Colonia",
"imdb": 7.4,
"category": "Romance"
},
{
"name": "Love",
"imdb": 6.0,
"category": "Romance"
},
{
"name": "Bride Wars",
"imdb": 5.4,
"category": "Romance"
},
{
"name": "AlphaJet",
"imdb": 3.2,
"category": "War"
},
{
"name": "Ringing Crime",
"imdb": 4.0,
"category": "Crime"
},
{
"name": "Joking muck",
"imdb": 7.2,
"category": "Comedy"
},
{
"name": "What is the name",
"imdb": 9.2,
"category": "Suspense"
},
{
"name": "Detective",
"imdb": 7.0,
"category": "Suspense"
},
{
"name": "Exam",
"imdb": 4.2,
"category": "Thriller"
},
{
"name": "We Two",
"imdb": 7.2,
"category": "Romance"
}
]

# Write a function that takes a single movie and returns True if its IMDB score is above 5.5
def first_funcc(mov):
    if mov['imdb'] > 5.5:
        return True
    else:
        return False
    
print(first_funcc(movies[0]))  
print(first_funcc(movies[2]))


# Write a function that returns a sublist of movies with an IMDB score above 5.5.
def second_func(mov):
    result = []  
    for mov in movies:
        if mov['imdb'] > 5.5:
            result.append(mov)
    return result

good = second_func(movies)
for m in good:
    print(m['name'], "-", m['imdb'])


# Write a function that takes a category name and returns just those movies under that category.
def third_f(mov, c_name):
    result = []
    for mov in movies:
        if mov['category'] == c_name:
            result.append(mov)
    return result

name = input("enter film category: ") 
a = third_f(movies, name)
for m in a:
    print(m['name'], "-", m['category'])


# Write a function that takes a list of movies and computes the average IMDB score.
def fourth_f(mov):
    total = 0
    for mov in movies:
        total += mov['imdb']  
    return total / len(movies)  

avg = fourth_f(movies)
print("avg:", avg)


# Write a function that takes a category and computes the average IMDB score.
def fifth_f(mov, name):
    total = 0
    count = 0
    for mov in movies:
        if mov['category'] == name:
            total += mov['imdb']
            count += 1
    if count == 0:  
        return 0
    return total / count

category = input("enter category: ")
avg = fifth_f(movies, category)
print(category + " avarage: " + str(avg))
