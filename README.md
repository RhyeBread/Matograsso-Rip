# Matograsso-Rip
A python program that'll rip from Matograsso.jp using pillow, BeautifulSoup, and request (Works with InternetArchive) 

## How to install requirements
In the place where you put your download, write CMD in the filepath (C:\Something\Downloads\DL). In the terminal, write
```cmd
pip install -r requirements.txt
```
and you should be able to download all of it.

## How to use the program
### Folder Pathing
Choose which chapter you'd like to use (We'll be using the first chapter of *Dampier's Delicious Adventure*). Firstly, input the folder path you'd like to have your saved images in. Here's an example
```
Enter download path: C:\\User\\ExamplePath\\ExampleFolder\\
```
Note that the "\\\\" are imperitive. I tested without them and they downloaded in the wrong place with the wrong name. Sometimes it just crashed.
### Inputting website
Next, you put the website you'd like to use
```cmd
Enter chapter URL: https://matogrosso.jp/serial/dampier_01-97/
```
or
```cmd
Enter chapter URL: https://web.archive.org/web/20240601221238/https://matogrosso.jp/serial/dampier_01-97/
```
For Internet Archive
### Inputing Series Name
Finally, the series name: It really doesn't matter. Just as long as you can recognize what they are since this is only used to name your images
```
Enter series abbreviation: DPDA
```
And now here's an example of how this code would look (Note that it doesn't have "\\\\" at the end of the path. However, it's mearly cosmetic; it shouldn't have any real effect on the file name):
```cmd
Enter download path: C:\\raws\\
Enter chapter URL: https://matogrosso.jp/serial/dampier_01-97/   
Enter series abbreviation: DPDA
Path: C:\\raws\\DPDA_0.jpg
Image #0 successfully downloaded.
Path: C:\\raws\\DPDA_1.jpg
Image #1 successfully downloaded.
Path: C:\\raws\\DPDA_2.jpg
Image #2 successfully downloaded.
Path: C:\\raws\\DPDA_3.jpg
Image #3 successfully downloaded.
[...]
All images have been downloaded.
```

## Author's Note ##
Should any mishaps occur, let me know. Since this is basically an amateur program, there's probably some bugs. Any feedback would be nice too!
