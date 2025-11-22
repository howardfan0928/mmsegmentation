# Copyright (c) OpenMMLab. All rights reserved.
from mmseg.registry import DATASETS
from .basesegdataset import BaseSegDataset


@DATASETS.register_module()
class ISIC2018(BaseSegDataset):
    """
    ISIC2018 Dataset
    """
    METAINFO = dict(
        classes=('globules', 'negative_network', 'pigment_network', 'milia_like_cyst', 'streaks'),
        palette=[[255, 255, 255], [0, 0, 255], [0, 255, 255], [0, 255, 0],[255, 255, 0]])

    def __init__(self,
                 img_suffix='.jpg',
                 seg_map_suffix='.jpg',
                 reduce_zero_label=True,
                 **kwargs) -> None:
        super().__init__(
            img_suffix=img_suffix,
            seg_map_suffix=seg_map_suffix,
            reduce_zero_label=reduce_zero_label,
            **kwargs)
