import pandas as pd
import numpy as np

"""
Series: 一維陣列，類似於 list 或 NumPy 的陣列
DataFrame: 二維的表格型數據結構，可以想象成一個 Excel 表格或 SQL 表
"""

def series_pd():
    s = pd.Series([1, 3, 5, 7, 9])      # 可以從列表、字典或直接從標量值創建 Series
    return s

def dataframe_pd():    
    # DataFrame 是一種二維數據結構，可以存儲不同類型的列
    # 創建 DataFrame 的各種方法
    data1 = [       # 每個字典代表一行，字典的鍵是列名，值是數據值
    {'name': 'Brian', 'age': 24, 'job': 'doctor'},      
    {'name': 'Julia', 'age': 30, 'job': 'engineer'},
    {'name': 'Andy',  'age': 28, 'job': 'teacher'}
    ]
    df1 = pd.DataFrame(data1)     

    data2 = {       # 字典的鍵是列名，值是列的數據，以列表或Series形式
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [24, 30, 28],
    'job': ['Engineer', 'Designer', 'Teacher']
    }
    df2 = pd.DataFrame(data2)

    rows = [        # 直接通過傳遞一個列表的列表來創建，並且可以指定列名
    ['Alice', 24, 'Engineer'],
    ['Bob', 30, 'Designer'],
    ['Charlie', 28, 'Teacher']
    ]
    col_names = ['name', 'age', 'job']
    df3 = pd.DataFrame(rows, columns=col_names)

    s1 = pd.Series([1, 2, 3])           # 每個 Series 代表一列
    s2 = pd.Series(['Alice', 'Bob', 'Charlie'])
    s3 = pd.Series([24, 30, 28])
    df4 = pd.DataFrame({'id': s1, 'name': s2, 'age': s3})
    return f"{df1}\n{df2}\n{df3}\n{df4}"

def property_pd():      # 各種屬性
    data = [       
    {'name': 'Brian', 'age': 24, 'job': 'doctor'},      
    {'name': 'Julia', 'age': 30, 'job': 'engineer'},
    {'name': 'Andy',  'age': 28, 'job': 'teacher'}
    ]
    df = pd.DataFrame(data)
    """
    df.shape: 顯示 DataFrame 的形狀，即行數和列數
    df.index: 顯示 DataFrame 的索引（行標籤）
    df.columns: 顯示 DataFrame 的列名
    df.info(): 顯示 DataFrame 的摘要信息，包括列的數量、每列非空值的數量、每列的數據型態等
    df.describe(): 查看數據統計摘要
    df.head(): 查看前幾行
    df.size: 顯示 DataFrame 中元素的總數量（行數 x 列數）
    df.empty: 如果 DataFrame 為空，返回 True；否則返回 False
    """
    return f'形狀:{df.shape}\n索引:{df.index}\n列名:{df.columns}\n摘要訊息:{df.info()}\n\
        數據摘要:{df.describe()}\n前幾行:{df.head()}\n元素總數量:{df.size}\n是否為空:{df.empty}'

def row_column_data():        # 取得欄位資料
    data = [       
    {'name': 'Brian', 'age': 24, 'job': 'doctor'},      
    {'name': 'Julia', 'age': 30, 'job': 'engineer'},
    {'name': 'Andy',  'age': 28, 'job': 'teacher'}
    ]
    df = pd.DataFrame(data)

    # 通過列名取得欄位
    data1 = df['name']      

    # 使用 . 操作符
    data2 = df.name         

    # 使用iloc，基於列的整數位置（index）來取得列
    # 單個元素
    element1 = df.iloc[0, 0]  # 第一行第一列的元素
    
    # 某一行
    row1 = df.iloc[2]  # 第三行的所有列
   
    # 某幾行
    rows1 = df.iloc[0:2]  # 前兩行的所有列

    # 某幾列
    columns1 = df.iloc[:, 1:3]  # 所有行的第二和第三列

    # 特定行列
    sub_df1 = df.iloc[1:3, 0:2]  # 第二到第三行和第一到第二列的子集


    # 使用 loc，基於列的欄位名稱取得列
    # 單個元素
    element2 = df.loc[0, 'name']  # 標籤為 0 的行和名為 'name' 的列

    # 某一行
    row2 = df.loc[0]  # 標籤為 0 的行

    # 某幾行
    rows2 = df.loc[0:1]  # 0 到 1 的行

    # 某幾列
    columns2 = df.loc[:, ['name', 'age']]  # 所有行的 '姓名' 和 '年紀'

    # 特定行列
    sub_df2 = df.loc[1:2, 'name':'job']  # 特定範圍的標籤行列

    return f'{data1}\n\n{data2}\n\n{element1}\n\n{row1}\n\n{rows1}\n\n\
        {columns1}\n\n{sub_df1}\n\n{element2}\n\n{row2}\n\n{rows2}\n\n\
            {columns2}\n\n{sub_df2}'

def add_new_column():       # 新增列
    data = {'apples': [3, 2], 'oranges': [4, 6]}
    df = pd.DataFrame(data)

    df['bananas'] = [5, 3]       # 增加一列 bananas，如果列不存在，將創建一個新列
    df_new = df.assign(bananas=[5,3])       # 使用 assign 增加一列 bananas，返回一個新的 DataFrame，不改變原來的 
    return df, df_new

def add_new_row():          # 新增行
    data = {'apples': [3, 2], 'oranges': [4, 6], 'bananas': [5, 3]}
    df = pd.DataFrame(data)
    new_row1 = {'apples': 7, 'oranges': 8, 'bananas': 2}
    new_row2 = {'apples': 20, 'oranges': 30, 'bananas': 40}

    # 使用 append 添加一行或者另一個 DF 的多行，會返回一個新的 DF，不改變原來的 DF
    df_new1 = df.append(new_row1, ignore_index=True)

    # 使用 concat 合併兩個 DataFrame，是增加多行數據的有效方法
    df_new2 = pd.concat([df, pd.DataFrame([new_row2])], ignore_index=True)   
    return df_new1, df_new2

def duplicate_data():
    # 去除重複數據
    data = {
    'name': ['Tom', 'Tom', 'Alice', 'Bob', 'Alice'],
    'age': [20, 20, 25, 30, 25],
    'city': ['Taipei', 'Taipei', 'Kaohsiung', 'Tainan', 'Kaohsiung']
    }
    df = pd.DataFrame(data)
    df_unique = df.drop_duplicates()
    return df_unique

def dropna_data():
    # 缺失值可以用多種方式處理
    df = pd.DataFrame({'A': [1, np.nan, 3],
                       'B': [4, 5, np.nan],
                       'C': [np.nan, np.nan, np.nan]})
    
    # 刪除含有缺失值的行
    dn1 = df.dropna()

    # 刪除含有缺失值的列，
    # 設置 axis 參數為 1 或 'columns' 可以刪除含有缺失值的列。
    dn2 = df.dropna(axis=1)
    dn3 = df.dropna(axis='columns')

    # 只刪除全部為 NaN 的行或列
    dn4 = df.dropna(how='all')

    # 刪除非缺失值少於 2 個的行
    dn5 = df.dropna(thresh=2)
    """
    dropna() 還提供了一些可選參數，以便更靈活地處理缺失值：
    how:'any'（默認）表示只要有缺失值就刪除，'all' 表示當所有值都是缺失值時才刪除
    thresh: 設置一個閾值，只有非缺失值的數量小於這個數時才刪除
    subset: 在一個行或列的子集上應用這些規則
    """
    return f'{dn1}\n\n{dn2}\n\n{dn3}\n\n{dn4}\n\n{dn5}'

def fillna_data():
    # 填充：用固定值、平均數、中位數或其他算法預測的值填充缺失值
    df = pd.DataFrame({'A': [1, np.nan, 3],
                       'B': [4, 5, np.nan],
                       'C': [np.nan, np.nan, np.nan]})
    # 使用固定值填充
    fn1 = df.fillna(0)

    # 使用各列的平均值填充
    fn2 = df.fillna(df.mean())

    # 向前填充
    fn3 = df.fillna(method='ffill')     # 反過來就是 bfill
    return f'{fn1}\n\n{fn2}\n\n{fn3}'

def astype_data():      # 數據類型轉換，以確保每列數據的類型正確
    df = pd.DataFrame({'A': ['1', '2', '3'],
                       'B': ['1.1', '2.2', '3.3'],
                       'C': ['2021-01-01', '2021-01-02', '2021-01-03'],
                       'D': ['apple', 'banana', 'cherry']})

    df['A'] = df['A'].astype(int)           # 字符串轉整數
    df['B'] = df['B'].astype(float)         # 字符串轉浮點數
    df['C'] = pd.to_datetime(df['C'])       # 字符串轉日期
    df['D'] = df['D'].astype('category')    # 字符串轉類別型
    return df

def correct_error_data():
    # 修正數據錯誤，比如負的年齡、無名氏等
    df = pd.DataFrame({'Age': [29, -1, 0, 25, 120],
                    'Salary': ['10000$', '9000$', '8000$', '7000$', '6000$'],
                      'Name': ['Alice', 'Bob', '', 'Charlie', 'David']})

    # 條件賦值，使用條件表達式對特定條件下的值進行修正 以下是修正年齡
    df.loc[df['Age'] < 0, 'Age'] = df['Age'].median()
    df.loc[df['Age'] > 100, 'Age'] = df['Age'].median()

    # 正則表達式，對字符串類型的數據，可以使用正則表達式來修正 以下是修正薪水格式
    df['Salary'] = df['Salary'].str.replace('$', '').astype(int)

    # 替換值，使用 replace() 函數可以替換 DataFrame 中的特定值 以下是修正空名字
    df['Name'] = df['Name'].replace('', 'Unknown')
    return df

def combine_data():
    # DataFrame 資料合併
    df1 = pd.DataFrame({'A': ['A0', 'A1', 'A2'],
                        'B': ['B0', 'B1', 'B2']},
                       index=['K0', 'K1', 'K2'])

    df2 = pd.DataFrame({'C': ['C0', 'C2', 'C3'],
                        'D': ['D0', 'D2', 'D3']},
                       index=['K0', 'K2', 'K3'])

    # concat 用於沿一個軸將多個對象堆疊在一起
    result1 = pd.concat([df1, df2], axis=1)  # 沿著列合併

    """
    merge 可以沿一個或多個鍵合併兩個數據框架
    pd.merge(left, right, how='inner', on=None)
    參數:
    left: 一個 DataFrame
    right: 另一個 DataFrame
    on: 用於連接的列名，必須在左右 DataFrame 對象中找到
    how: {'left', right', 'outer', 'inner'}, 預設為 'inner'，決定了合併的方式
    """
    result2 = pd.merge(df1, df2, left_index=True, right_index=True, how='inner')  

    # join 用於在列上合併，但通過索引來合併
    result3 = df1.join(df2)  # df1 作為主DataFrame，將 df2 合併進來
    return f"{result1}\n\n{result2}\n\n{result3}"

def read_file():
    """
    讀取 CSV 文件
    pd.read_csv(filepath_or_buffer, sep=',', ...)
    filepath_or_buffer: 文件的路徑或類似的對象
    sep: 字段分隔符號，默認為 ','
    """

    """
     讀取 Excel 文件
     pd.read_excel(io, sheet_name=0, ...)
     io: Excel 文件的路徑或文件對象
     sheet_name: 要讀取的工作表名稱或索引，預設為第一個工作表
    """

    """
    讀取 SQL 數據庫
    pd.read_sql(sql, con, ...)
    sql: SQL 查詢字符串或 SQLAlchemy Selectable
    con: 數據庫連接對象
    """

    df = pd.read_json('test.json')
    return df

if __name__ == "__main__":
    series = series_pd()
    dataframe = dataframe_pd()
    property = property_pd()
    rc_data = row_column_data()
    add_col = add_new_column()
    add_row = add_new_row()
    duplicate = duplicate_data()
    dropna = dropna_data()
    # fillna = fillna_data()
    astype = astype_data()
    correct_error = correct_error_data()
    combine = combine_data()
    read = read_file()


    print(f"{series}")
    # print(f"{dataframe}")
    # print(f"{property}")
    # print(f"{rc_data}")
    # print(f"{add_col}")
    # print(f"{add_row}")
    # print(f"{duplicate}")
    # print(f"{dropna}")
    # print(f"{fillna}")
    # print(f"{astype}")
    # print(f"{correct_error}")
    # print(f"{combine}")
    # print(f"{read}")
    
    
    
    