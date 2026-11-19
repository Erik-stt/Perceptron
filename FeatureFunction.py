def get_my_features(x,y):
    
    features = []
    
    for i in range(3):
        true_func = "x="+x[-(i+1):]+"&y="+y
        features.append(true_func)
        
    return features
    