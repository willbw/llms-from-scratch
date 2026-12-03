# Chapter 1 - Understanding large language models

* llms are pretrained on large amounts of unlabelled text, to produce the foundation model. the the foundation model is finetuned - possible on instruction following ("translate this text to german" - and evaluated on how good the response is) or classification ("is this spam")

* original transformer architecture had an encoder module (parses source text into vector for processing) and a decoder module (takes source text, generates a translation)
* llms like GPT only implement decoder modeuls.
* general pretraining task is to predict next word in a sentence LLMs have emergent properties, like ability to classify, translate, summarize 


# Chapter 2 - working with text data
* preparing data and sampling

* what is an *embedding* ? raw text is categorical - we need a way to represent words as continuous valued vectors
    * note - the `word -> embedding` lookup is still categorical, but the way words are represnted is with continous values i.e. `[0.2; 0.928; 0.13]`
    * so its a mapping from `discrete object (word(s)|images|documents) -> continuous vector`
    * can be paragraphs, or documents etc. 


* Word2Vec
    *  words that appear in similar context should appear close to each other dimensionally if you 
    were able to plot out the vectors
    * "eagle" is close to "duck"
    * "London" is close to "Berlin" etc
    * can be many dimensions