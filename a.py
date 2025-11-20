def covid_cases():
    import requests
    from bs4 import BeautifulSoup

    head={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}
    url = "https://www.worldometers.info/coronavirus/country/india/"


    r = requests.get(url, headers=head)

    soup = BeautifulSoup(r.content, "html.parser")
    s = soup.find_all('li', attrs={"class":"news_li"})[0].strong.text
    a = list(soup.find('li', attrs={"class":"news_li"}).strong.next_siblings)[1].text
    st = "there are" + " " + s
    sh = "and" + " " + a
    return st, sh
