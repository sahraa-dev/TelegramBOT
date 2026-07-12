import requests
import random

def get_movie_by_id(movie_id):
    url = f'https://moviesapi.ir/api/v1/movies/{movie_id}'#اگر علامت ؟ داشت اجباری نداشت اختیاری

    response = requests.get(url)  #هردو نوع رو اینطور فراخوانی میکنیم

    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()

        title = response['title']
        year = response['year']
        director = response['director']
        actors = response['actors']

        return(title, year, director, actors)
    
#---------------------
def get_movie_by_name(movie_name):
    url = 'https://moviesapi.ir/api/v1/movies'#فقط از سایته صدا میزنه

    my_dict = {'q': movie_name}#تو خوده راهنما گفته q
    response = requests.get(url, params=my_dict)

    if response.status_code != 200:#مخالف کد 200 باشه 
        return " ERROR "
    else:
        
        response = response.json()
        response = response['data'][0]#خوده قسمت کد دیتا تو مجموعه 0
        title = response['title']
        year = response['year']
        genres = response['genres']
        return (title, year, genres)# از زیر مجموعه 0 میگیریم 
def get_random_movie():
    movie_id = random.randint(1,250)
    return get_movie_by_id(movie_id)


if __name__ == '__main__':# اگر خودش باشه اجرا بشه توی همین صفحه ن ادقام شده
    #id_movie = input('enter id: ')
    #result = get_movie_by_id(id_movie)
    #print(result)این برای دف اولیه
    movie_name = input('enter movie: ')
    result = get_movie_by_name(movie_name)
    print(f'result: {result}') 