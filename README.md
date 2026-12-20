# TinyPaste
A text sharing service, which allows users to share their text with link to each other. It is a **Server side rendered application**. 

<img width="954" height="714" justify-items:center alt="quickshot_261219_195606" src="https://github.com/user-attachments/assets/0adfaedf-ac0b-43fc-a161-49ad75f231fa" />

## Tech Stack:
1. Python
2. FastAPI
3. HTML5
4. Tailwind.css
5. PostgreSQL

## Features : 
1. User enters a title.
2. User enters the text. 
3. Clicks Create Paste. 
4. Server generates a unique URL using fastapi and postgresql. 
5. Anyone with url can view the text. 

## Data Base table:
| **Column** | **Type** |
| --- | --- |
| id | Integer |
| title | String |
| content | Text |
| created_at | DateTime |

## What purpose does file server purpose ?
- `main.py` - python code
- `index.html` - hosts home page
- `view.html` - gives output

## License
Look `License` for more information. 

## Contributions
Feel free to fork, add feature and push the update. 

