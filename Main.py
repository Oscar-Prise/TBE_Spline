import torch, gc
import numpy as np
import multiprocessing as mp
from Controller_Spline_TBE import Spline_TBE
from Exo import Exo

if __name__ == '__main__':

    # Garbage collection
    gc.collect()
    torch.cuda.empty_cache()
    mp.set_start_method('spawn', force=True)

    # Trial setting'
    subject = 'Changseob'
    body_mass_kg = 74  # kg

    # Condition setting
    condition = 'flexion_sweep'
    peak_times = np.arange(90, 90 + 1, 2)

    pulse_after_start = 10  # seconds
    trial_dur_sec = 60 * .5  # seconds
    adjustment_duration = 1  # seconds
    exo_ON = True

    # Trigger setting
    trigger_type = "mocap"  # "mocap" or "overground"
    # Exo setting
    Exo = Exo()

    for peak_time in peak_times:

        # trial_name = f'{subject}_{condition}'
        trial_name = f'{subject}-{condition}-peak_time_{peak_time}'

        # Initialize Control loop class
        controller = Spline_TBE(Exo, trial_name, trigger_type, adaptation_ON=True,
                        pulse_after_start=pulse_after_start, trial_dur_sec=trial_dur_sec,
                        adjustment_duration=adjustment_duration, body_mass_kg=body_mass_kg, peak_time_=peak_time,
                        )

        controller.run_loop(exo_ON)