"""Per-tower time-window CSV partitioner."""

import os
import pandas as pd


class TimeWindowPartitioner:
    """Partition records by time windows."""
    
    def __init__(self, archive_dir: str = "./archive"):
        self.archive_dir = archive_dir
        os.makedirs(archive_dir, exist_ok=True)
    
    def partition_by_tower(self, records: list, tower_id: str) -> str:
        """Partition records by tower ID."""
        df = pd.DataFrame(records)
        tower_dir = os.path.join(self.archive_dir, tower_id)
        os.makedirs(tower_dir, exist_ok=True)
        
        filename = f"{tower_id}_{pd.Timestamp.now().strftime('%Y%m%d')}.csv"
        filepath = os.path.join(tower_dir, filename)
        df.to_csv(filepath, index=False)
        return filepath
    
    def partition_by_time(self, records: list, window_days: int = 7) -> dict:
        """Partition records by time window."""
        df = pd.DataFrame(records)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        df['window'] = df['timestamp'].dt.floor(f'{window_days}D')
        
        filepaths = {}
        for window, group in df.groupby('window'):
            filename = f"window_{window.strftime('%Y%m%d')}.csv"
            filepath = os.path.join(self.archive_dir, filename)
            group.to_csv(filepath, index=False)
            filepaths[str(window)] = filepath
        
        return filepaths
    
    def get_window_records(self, start_time, end_time) -> pd.DataFrame:
        """Get records within time window."""
        all_files = [f for f in os.listdir(self.archive_dir) if f.endswith('.csv')]
        
        records = []
        for file in all_files:
            filepath = os.path.join(self.archive_dir, file)
            df = pd.read_csv(filepath)
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            mask = (df['timestamp'] >= start_time) & (df['timestamp'] <= end_time)
            records.append(df[mask])
        
        if records:
            return pd.concat(records, ignore_index=True)
        return pd.DataFrame()
