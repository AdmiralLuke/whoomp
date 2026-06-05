from parser import *
import h5py
import os


def save(records: list[HistoricalRecord] , path: str = "../data/data.hdf5") -> bool:
    """
    Updates a given HDF5-file with the given data. If the file don't exist yet, it will be created

    returns True on success, else False
    """

    # read, write if exists or create otherwise
    f = h5py.File(path, 'a')

    # assumption: HistoricalRecords are already sorted
    unix = f.require_dataset('unix')



def load(path: str, t_from = None, t_to = None) -> list[HistoricalRecord]:
    pass