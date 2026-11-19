from Perceptron import Perceptron
from FeatureFunction import get_my_features

class Analyzer(object):

    def __init__(self, training_data):

        #This is the set of
        self.unique_labels_set = set()

        self.training_data = training_data

        for pair in self.training_data: #2-tuple
            self.unique_labels_set.add(pair[1])

        self.unique_labels = list(self.unique_labels_set)

        #The feature function passed as an argument is stored in a self. variable
        self.get_my_features = get_my_features



        #Train perceptron object

        self.perc_obj = Perceptron(self.unique_labels, self.get_my_features)
        self.perc_obj.train(self.training_data)


    def predict(self, test_data):

        predicted_ys = []

        for x in test_data:
            y = self.perc_obj.predict(x)
            predicted_ys.append(y)

        return predicted_ys



#def main():


#if __name__
