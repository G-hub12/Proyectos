
## Este fichero permite que los datos asociados a los tests no se solapen con 
# los datos del propio fichero donde se gestiona la información.
import sys
DATABASE_PATH = 'libros.csv'
if 'pytest' in sys.argv[0]:
    DATABASE_PATH = 'tests/libros_tests.csv' ## Habiendo hecho esto, se consigue crear un nuevo fichero
                                       ## de almacenamiento de la información para realizar los tests
                                       # y de esta manera no se solapa la información con la del gestor principal
