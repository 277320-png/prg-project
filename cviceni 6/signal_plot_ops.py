import matplotlib.pyplot as plt

def load_signal_from_txt(path):
    with open (path, 'ekg_signal.txt', encoding='utf-8') as file:
        def signal_min(values):
                return min(values) if values else None
        def signal_max(values):
                return max(values) if values else None
        def signal_avg(values):
                return sum(values) / len(values)


