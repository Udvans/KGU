class ReversedMyList:
	def __init__(self,Spisk=[]):
		self.Spisk= Spisk
		self.Spisk.reverse()

	def __len__(self):
		return len(self.Spisk)
	
	def __getitem__(self, x):
		try:
			return (self.Spisk[x])
		except IndexError:
			return None
		