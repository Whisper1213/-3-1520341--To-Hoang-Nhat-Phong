from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
import data
import pandas as pd
m = pd.DataFrame(data.data)
print(m)
managers = pd.DataFrame({
    'manager':['ManIT','ManHR','ManFin'],
    'department':['IT','HR','Finance']
})
print('Задание 1:')
print(managers)
print('Задание 2:')
m = pd.merge(m,managers,on='department')
print(m)
print('Задание 3:')
m = pd.concat([m,pd.DataFrame([{
    'name':"Новый",
}])])
print(m)
print('Задание 4:')
m = m.reset_index(drop=True)
print(m)