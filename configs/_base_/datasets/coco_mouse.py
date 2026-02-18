dataset_info = dict(
    dataset_name="mouse",
    paper_info=dict(
        author="Cao, Jinkun and Tang, Hongyang and Fang, Hao-Shu and "
        "Shen, Xiaoyong and Lu, Cewu and Tai, Yu-Wing",
        title="Cross-Domain Adaptation for Animal Pose Estimation",
        container="The IEEE International Conference on " "Computer Vision (ICCV)",
        year="2019",
        homepage="https://sites.google.com/view/animal-pose/",
    ),
    keypoint_info={
        0: dict(name="nose", id=0, color=[255, 128, 0], type="upper", swap=""),
        1: dict(name="l_ear", id=1, color=[0, 255, 0], type="upper", swap="r_ear"),
        2: dict(name="r_ear", id=2, color=[0, 255, 0], type="upper", swap="l_ear"),
        3: dict(name="l_leg", id=3, color=[0, 255, 0], type="lower", swap="r_leg"),
        4: dict(name="r_leg", id=4, color=[0, 255, 0], type="lower", swap="l_leg"),
        5: dict(name="tail_base", id=5, color=[51, 153, 255], type="lower", swap=""),
        6: dict(name="mid_tail", id=6, color=[51, 153, 255], type="lower", swap=""),
        7: dict(name="tail_tip", id=7, color=[51, 153, 255], type="lower", swap=""),
    },
    skeleton_info={
        0: dict(link=("nose", "l_ear"), id=0, color=[51, 153, 255]),
        1: dict(link=("nose", "r_ear"), id=1, color=[0, 255, 0]),
        2: dict(link=("tail_base", "nose"), id=2, color=[255, 128, 0]),
        3: dict(link=("tail_base", "l_leg"), id=3, color=[0, 255, 0]),
        4: dict(link=("tail_base", "r_leg"), id=4, color=[255, 128, 0]),
        5: dict(link=("tail_base", "mid_tail"), id=5, color=[51, 153, 255]),
        6: dict(link=("mid_tail", "tail_tip"), id=6, color=[51, 153, 255]),
    },
    joint_weights=[1] * 8,
    # Note: The original paper did not provide enough information about
    # the sigmas. We modified from 'https://github.com/cocodataset/'
    # 'cocoapi/blob/master/PythonAPI/pycocotools/cocoeval.py#L523'
    sigmas=[0.1] * 8,
)