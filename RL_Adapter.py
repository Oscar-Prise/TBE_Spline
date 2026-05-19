import torch, os, time, random
import numpy as np
import multiprocessing as mp
from torch.utils.data import Dataset, Subset, DataLoader
from scipy.signal import find_peaks

class RL_Adapter():
    def __init__(self, adaptation_ON):
        self.adaptation_ON = adaptation_ON

        self.input_q = mp.Queue()
        self.output_q = mp.Queue()

        # # Start the new standalone worker process
        # self.adaptation_process = mp.Process(
        #     target=self.adaptation_worker_process,
        #     args=(self.input_q, self.output_q,)
        # )
        # self.adaptation_process.start()
    
    def trigger_update(self, side, states, actions):
        actions['peak_extension_torque'] = round(np.random.uniform(-0.4, -0.35), 3)
        actions['peak_flexion_torque'] = round(np.random.uniform(0.2, 0.25), 3)
        
        return actions