public class SearchRotatedSortedArray {
    public int search(int[] nums, int target) {
        int low = 0;
        int high = nums.length-1;

        

    while(low<=high){
        int mid = low + (high - low)/2;
        if(nums[mid]==target){
          return mid;
        }else{
          //check if left side is sorted
          if(nums[low]<=nums[mid]){
            if(nums[low]  <=  target  && nums[mid]>target)
            {
              high = mid -  1;
            }
            else{
              low = mid +1 ;
            }
          }else {//right side
            if(nums[mid] < target  && nums[high]>=target)
            {
              low = mid +  1;
            }
            else{
              high = mid - 1 ;
            }
        }
     }   
    }return -1;
  }

  public static void main(String[] args) {
      SearchRotatedSortedArray solution = new SearchRotatedSortedArray();
      
      int[] nums1 = {4,5,6,7,0,1,2};
      System.out.println("Test 1 - Search for 0: " + solution.search(nums1, 0));
      System.out.println("Test 2 - Search for 3: " + solution.search(nums1, 3));
      
      int[] nums2 = {1};
      System.out.println("Test 3 - Search for 0: " + solution.search(nums2, 0));
      System.out.println("Test 4 - Search for 1: " + solution.search(nums2, 1));
      
      int[] nums3 = {3,1};
      System.out.println("Test 5 - Search for 1: " + solution.search(nums3, 1));
  }
}
