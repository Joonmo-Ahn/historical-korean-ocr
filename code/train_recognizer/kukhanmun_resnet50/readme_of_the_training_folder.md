train_files  6800000
valid_files   100000
test_files    168746

size : 128 * 128



class ImageTransform:
    def __init__(self, resize, mean, std):
        self.data_transform = {
            'train': A.Compose([
                A.ToGray(p = 0.5),                                # 
                A.Resize(height = resize[0], width = resize[1]),
                A.Rotate(limit = 35, p = 0.5),
                A.RandomBrightnessContrast(p=0.5),
                A.Normalize(mean = mean, std = std),
                ToTensorV2()
            ]),
            'valid': A.Compose([
                # A.ToGray(p = 1),
                A.Resize(height = resize[0], width = resize[1]),
                A.Normalize(mean = mean, std = std),
                ToTensorV2()
            ])
        }
    def __call__(self, img, phase):
        return self.data_transform[phase](image = img)['image']
