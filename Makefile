

all:
	python manage.py makemigrations --no-color 
	python manage.py migrate --no-color

check:
	ruff check .

clean:
	rm -f db.sqlite3 
	find . -type d -name __pycache__ | xargs rm -rf
	rm -f swsm/migrations/0*.py euser/migrations/0*.py
