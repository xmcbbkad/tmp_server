# Flask Server

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Server address: `http://127.0.0.1:5000`

## APIs

### 1. Extract characters

`POST /extract_character`

Request:

```json
{
  "scrpit_id": "xxx"
}
```

Response:

```json
{
  "characters": [
    {
      "name": "Betty",
      "description": "Betty is a character mentioned in the script."
    },
    {
      "name": "Bob",
      "description": "Bob is a character mentioned in the script."
    }
  ]
}
```

### 2. Generate profile prompt

`POST /generate_profile_prompt`

Request:

```json
{
  "name": "Bob",
  "description": "a good boy"
}
```

Response:

```json
{
  "prompt": "Create a detailed visual portrait of Bob. Character description: a good boy. Include age impression, hairstyle, clothing, body shape, facial expression, and cinematic lighting."
}
```

### 3. Generate image

`POST /generate_img`

Request:

```json
{
  "prompt": "a boy is about 180cm tall"
}
```

Response:

```json
{
  "img_url": "https://example.com/generated/xxx.jpg"
}
```

## Notes

- `scrpit_id` and `descripton` from your examples are accepted for compatibility.
- `/generate_img` currently returns a mock URL. Replace it with a real model call when ready.
- `/extract_character` currently uses demo script content stored in `app.py`.
