class Perceptron(object):
    """
    'labels' might be POS-tags. my_features are functions [f1, f2, ... ,fN] belonging together with every 'weight', 
    θ1, θ2, ... , θN. Firstly, the weights are decided through iteration. Then, in the predict method, 
    the summation is done for every y (y being a tag) and that y is chosen which maximized the sum.
    """ 
     
    def __init__(self, labels, my_features):




        #list of labels to be used in methods predict and train 
        self.labels = labels

        #the function my_features is stored here
        self.my_features = my_features

        #self.parameters = [] #The index of the parameter corresponds to the index of the feature function belonging to
                             #it in the list below, and vice versa.

        #self.feature_functions = []
        #Maybe use defaultdict
        self.FeatureFunc_Param = {}


    def predict(self, x):

        scores_and_labels = []

        for i in range(len(self.labels)): #Goes through the labels
            true_functions = self.my_features(x, self.labels[i]) #Stores the true functions of x and y
            score = 0

            for func in true_functions:
                #for i in range(len(self.feature_functions)): #Finds the feature function in order to find its parameter
                #    if func == self.feature_functions[i]:
                for func_param in self.FeatureFunc_Param:
                    if func == func_param
                        score += self.FeatureFunc_Param[func_param] #Adds the parameter value to the score
                    else:
                        continue

            score__and_label = (score, self.labels[i])
            scores__and_labels.append(score__and_label)

        max_score = max(scores_and_labels)

        y = max_score[1]

        return y


    def train(self, data):


        #Var har jag alla mina θi?
        #Before the training part starts, all parameters are set to 0
        for i in range(len(data)):

            true_functions = self.my_features(data[i][0], data[i][1])

            #Adds the true functions to self.FeatureFunc_Param
            for function in true_functions:
                if function in self.FeatureFunc_Param:
                    continue
                else:
                    self.FeatureFunc_Param[function] = 0 #Adds the feature function if it doesn't exist in the dict of feature function - parameter


        #Train

        for i in range(5): #T

            for i in range(len(data)): #data är listan av tvåtupler, 

                #Find ŷ, the predicted label acco

                scores_and_labels = []

                for j in range(len(self.labels)): #Goes through the labels
                    true_functions = self.my_features(data[i][0], self.labels[j]) #Stores the true functions of x and y
                    score = 0

                    for func in true_functions:
                        for func_param in self.FeatureFunc_Param:
                            if func == func_param
                                score += self.FeatureFunc_Param[func_param] #Adds the parameter value to the score
                            else:
                                continue

                score__and_label = (score, self.labels[i])
                scores__and_labels.append(score__and_label)

                max_score = max(scores_and_labels)

                ŷ = max_score[1]

                #Update parameters

                #If y == ŷ: do nothing, else:

                #True functions for y: param value: += 1

                #True functions for ŷ: param value: -= 1

                if ŷ == data[i][1]:
                    continue
                else:
                    true_functions_y = self.my_features(data[i][0], data[i][1])
                    true_functions_ŷ = self.my_features(data[i][0], ŷ)

                    for func in true_functions_y:
                        self.FeatureFunc_Param[func] += 1

                    for func in true_functions_ŷ:
                        self.FeatureFunc_Param[func] -= 1

        #End train
