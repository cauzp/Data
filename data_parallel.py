import pandas as pd
import os
from tqdm import tqdm
from multiprocessing import Pool, cpu_count

folder_path = r"C:\baidunetdiskdownload\2020年裁判文书数据\裁判文书"
csv_files = [f for f in os.listdir(folder_path) if f.endswith('.csv')]

def process_file(filename):
    file_path = os.path.join(folder_path, filename)
    court_counts = pd.Series(dtype=int)
    for chunk in pd.read_csv(file_path, chunksize=1000000):
        df_civil = chunk[chunk['案件类型'] == '民事案件']
        counts = df_civil['法院'].value_counts()
        court_counts = court_counts.add(counts, fill_value=0)
    return court_counts

if __name__ == "__main__":
    with Pool(cpu_count()) as pool:
        results = list(tqdm(pool.imap(process_file, csv_files), total=len(csv_files)))
    # 合并所有结果
    total_counts = pd.Series(dtype=int)
    for counts in results:
        total_counts = total_counts.add(counts, fill_value=0)
    result = total_counts.reset_index()
    result.columns = ['法院', '民事案件数量']
    result.to_csv(r"C:\baidunetdiskdownload\2020年各法院民事案件数量统计.csv", index=False)