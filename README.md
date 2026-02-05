# AirBnB Clone - MySQL

This is an educational project implementing an AirBnB clone with dual storage engines (FileStorage and DBStorage with MySQL/SQLAlchemy).

## Project Description

This project demonstrates understanding of:
- Object-Relational Mapping (ORM) with SQLAlchemy
- Dual storage engines (File-based and Database)
- MySQL database integration
- Unit testing with both storage engines
- Environment-based configuration

## Environment Variables

- `HBNB_ENV`: running environment ("dev" or "test")
- `HBNB_MYSQL_USER`: MySQL username
- `HBNB_MYSQL_PWD`: MySQL password
- `HBNB_MYSQL_HOST`: MySQL hostname
- `HBNB_MYSQL_DB`: MySQL database name
- `HBNB_TYPE_STORAGE`: storage type ("file" or "db")

## Setup

### MySQL Setup

Development database:
```bash
cat setup_mysql_dev.sql | mysql -hlocalhost -uroot -p
```

Test database:
```bash
cat setup_mysql_test.sql | mysql -hlocalhost -uroot -p
```

## Usage

### Console with FileStorage
```bash
./console.py
```

### Console with DBStorage
```bash
HBNB_MYSQL_USER=hbnb_dev HBNB_MYSQL_PWD=hbnb_dev_pwd HBNB_MYSQL_HOST=localhost HBNB_MYSQL_DB=hbnb_dev_db HBNB_TYPE_STORAGE=db ./console.py
```

### Creating Objects with Parameters
```bash
create State name="California"
create Place city_id="0001" user_id="0001" name="My_little_house" number_rooms=4 latitude=37.77
```

## Testing

Run all tests with FileStorage:
```bash
python3 -m unittest discover tests
```

Run all tests with DBStorage:
```bash
HBNB_ENV=test HBNB_MYSQL_USER=hbnb_test HBNB_MYSQL_PWD=hbnb_test_pwd HBNB_MYSQL_HOST=localhost HBNB_MYSQL_DB=hbnb_test_db HBNB_TYPE_STORAGE=db python3 -m unittest discover tests
```

## Authors

Jean Nepo Munezero
Moses Mugisha
