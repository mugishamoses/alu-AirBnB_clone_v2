#!/bin/bash
# Project validation script

echo "=== AirBnB Clone v2 - Project Validation ==="
echo ""

# Check Python version
echo "1. Checking Python version..."
python3 --version
echo ""

# Check file permissions
echo "2. Checking file permissions..."
if [ -x console.py ]; then
    echo "✓ console.py is executable"
else
    echo "✗ console.py is not executable"
fi
echo ""

# Check for required files
echo "3. Checking required files..."
required_files=(
    "README.md"
    "console.py"
    "setup_mysql_dev.sql"
    "setup_mysql_test.sql"
    "models/__init__.py"
    "models/base_model.py"
    "models/state.py"
    "models/city.py"
    "models/user.py"
    "models/place.py"
    "models/review.py"
    "models/amenity.py"
    "models/engine/file_storage.py"
    "models/engine/db_storage.py"
)

for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo "✓ $file exists"
    else
        echo "✗ $file missing"
    fi
done
echo ""

# Check shebang lines
echo "4. Checking shebang lines..."
for file in console.py models/*.py models/engine/*.py tests/*.py tests/test_models/*.py; do
    if [ -f "$file" ]; then
        first_line=$(head -n 1 "$file")
        if [ "$first_line" = "#!/usr/bin/python3" ]; then
            echo "✓ $file has correct shebang"
        else
            echo "✗ $file has incorrect shebang: $first_line"
        fi
    fi
done
echo ""

# Check for docstrings
echo "5. Checking module docstrings..."
python3 -c "import models; print('✓ models module has docstring' if models.__doc__ else '✗ models module missing docstring')"
python3 -c "import models.base_model; print('✓ base_model module has docstring' if models.base_model.__doc__ else '✗ base_model module missing docstring')" 2>/dev/null || echo "✗ Cannot import models.base_model (SQLAlchemy may not be installed)"
echo ""

# Check PEP8 compliance (if pycodestyle is installed)
echo "6. Checking PEP8 compliance..."
if command -v pycodestyle &> /dev/null; then
    pycodestyle models/ tests/ console.py
    if [ $? -eq 0 ]; then
        echo "✓ All files are PEP8 compliant"
    else
        echo "✗ PEP8 violations found"
    fi
else
    echo "⚠ pycodestyle not installed, skipping PEP8 check"
    echo "  Install with: pip3 install pycodestyle"
fi
echo ""

# Check MySQL setup files
echo "7. Validating MySQL setup files..."
if grep -q "CREATE DATABASE IF NOT EXISTS hbnb_dev_db" setup_mysql_dev.sql; then
    echo "✓ setup_mysql_dev.sql contains database creation"
else
    echo "✗ setup_mysql_dev.sql missing database creation"
fi

if grep -q "CREATE DATABASE IF NOT EXISTS hbnb_test_db" setup_mysql_test.sql; then
    echo "✓ setup_mysql_test.sql contains database creation"
else
    echo "✗ setup_mysql_test.sql missing database creation"
fi
echo ""

echo "=== Validation Complete ==="
echo ""
echo "Next steps:"
echo "1. Install dependencies: pip3 install -r requirements.txt"
echo "2. Setup MySQL databases: cat setup_mysql_dev.sql | mysql -uroot -p"
echo "3. Run tests: python3 -m unittest discover tests"
