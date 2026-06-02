name

link

难度

notes

code

1. 两数之和


https://leetcode.cn/problems/two-sum/

easy



class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer,Integer> map=new HashMap<>();
        for(int i=0;i<nums.length;i++){
            if(map.containsKey(target-nums[i])){
                return new int[]{i,map.get(target-nums[i])};
            }
            map.put(nums[i],i);
        }
        return new int[2];
    }
}

49. 字母异位词分组

https://leetcode.cn/problems/group-anagrams/

mid

遍历，每个转char数组排序放入map

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String,List<String>> map=new HashMap<>();
        for(String str:strs){
            char[] ch=str.toCharArray();
            Arrays.sort(ch);
            String s=new String(ch);
            List<String> list=map.getOrDefault(s,new ArrayList<String>());
            list.add(str);
            map.put(s,list);
        }
        return new ArrayList<List<String>>(map.values());
    }
}

128. 最长连续序列

https://leetcode.cn/problems/longest-consecutive-sequence/

mid

遍历放入set

遍历set，没有比当前值小1的作为起始值while查找大一的值

class Solution {
    public int longestConsecutive(int[] nums) {
        Set<Integer> set=new HashSet<>();
        for(int num:nums){
            set.add(num);
        }
        int max=0;
        for(int num:set){
            if(!set.contains(num-1)){
                int cur=num;
                int len=1;
                while(set.contains(cur+1)){
                    cur++;
                    len++;
                }
                max=Math.max(max,len);
            }
        }
        return max;
    }
}

283. 移动零


https://leetcode.cn/problems/move-zeroes/

easy



class Solution {
    public void moveZeroes(int[] nums) {
        int l=0;int len=nums.length;
        for(int i=0;i<len;i++){
            if(nums[i]!=0){
                int tmp=nums[i];
                nums[i]=nums[l];
                nums[l]=tmp;
                l++;
            }
        }
    }
}

11. 盛最多水的容器

https://leetcode.cn/problems/container-with-most-water/

mid



class Solution {
    public int maxArea(int[] height) {
        int max=0;
        int l=0;
        int r=height.length-1;
        while(l<r){
            max=Math.max(max,(r-l)*Math.min(height[l],height[r]));
            if(height[l]<=height[r]){
                l++;
            }else{
                r--;
            }
        }
        return max;
    }
}

15. 三数之和

https://leetcode.cn/problems/3sum/

mid



class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        List<List<Integer>> res=new ArrayList<>();
        Arrays.sort(nums);
        int len=nums.length;
        for(int i=0;i<len-2;i++){
            if(i>0&&nums[i]==nums[i-1]){
                continue;
            }
            int l=i+1; int r=len-1;
            while(l<r){
                int sum=nums[i]+nums[r]+nums[l];
                if(sum==0){
                    res.add(Arrays.asList(nums[i],nums[l],nums[r]));
                    l++;
                    r--;
                    while(l<r&&nums[r]==nums[r+1]){
                        r--;
                    }
                    while(l<r&&nums[l]==nums[l-1]){
                        l++;
                    }
                }else if(sum>0){
                    r--;
                }else{
                    l++;
                }
                
            }
        }
        return res;
    }
}

42. 接雨水

https://leetcode.cn/problems/trapping-rain-water/description/?envType=study-plan-v2&envId=top-100-liked

hard

双指针并记录两边最大值，移动

class Solution {
    public int trap(int[] height) {
        int l=0; int r=height.length-1;
        int maxl=0;int maxr=0;
        int sum=0;
        while(l<r){
            maxl=Math.max(maxl,height[l]);
            maxr=Math.max(maxr,height[r]);
            if(height[l]<height[r]){
                sum+=(maxl-height[l]);
                l++;
            }else{
                sum+=(maxr-height[r]);
                r--;
            }
        }
        return sum;
    }
}

3. 无重复字符的最长子串

https://leetcode.cn/problems/longest-substring-without-repeating-characters/description/?envType=study-plan-v2&envId=top-100-liked

mid

滑动窗口，利用Set记录，向右滑动后先while删除左侧值直到右端值不存在Set中

class Solution {
    public int lengthOfLongestSubstring(String s) {
        char[] ch=s.toCharArray();
        int left=0;
        int max=0; 
        Set<Character> set=new HashSet<Character>();
        for(int i=0;i<ch.length;i++){
            while(set.contains(ch[i])){
                set.remove(ch[left]);
                left++;
                
            }
            set.add(ch[i]);
            max=Math.max(max,i-left+1);
        }
        return max;
    }
}

438. 找到字符串中所有字母异位词

https://leetcode.cn/problems/find-all-anagrams-in-a-string/

Mid

用长度26的int数组存储字母出现次数，用Arrays.equals判断是不是异位

class Solution {
    public List<Integer> findAnagrams(String s, String p) {
        int slen=s.length(); int plen=p.length();
        List<Integer> res=new ArrayList<Integer>();
        int[] scount=new int[26];
        int[] pcount=new int[26];
        if(slen<plen){
            return res;
        }
        for(int i=0;i<plen;i++){
            scount[s.charAt(i)-'a']++;
            pcount[p.charAt(i)-'a']++;
        } 
        if(Arrays.equals(scount,pcount)){
            res.add(0);
        }
        for(int i=0;i<slen-plen;i++){
            scount[s.charAt(i)-'a']--;
            scount[s.charAt(i+plen)-'a']++;
            if(Arrays.equals(scount,pcount)){
                res.add(i+1);
            }
        }
        return res;
    }
}

560. 和为 K 的子数组

https://leetcode.cn/problems/subarray-sum-equals-k/

mid

用hashmap记录从头到当前位置总和出现的次数

class Solution {
    public int subarraySum(int[] nums, int k) {
        Map<Integer,Integer> map=new HashMap<Integer,Integer>();
        int len=nums.length;
        map.put(0,1);
        int count=0;
        int sum=0;
        for(int i=0;i<len;i++){
            sum+=nums[i];
            if(map.containsKey(sum-k)){
                count+=map.get(sum-k);
            }
            map.put(sum,map.getOrDefault(sum,0)+1);
        }
        return count;
    }
}

239. 滑动窗口最大值

https://leetcode.cn/problems/sliding-window-maximum/

Hard

1.先处理nums==null k==0/1特殊情况
2.用Deque记录最大值下表（内部递减）
3.去除dq末尾小于当前值的值
4.判断左端点滑动窗口是否形成
5.左端点右移去除dq中左端点左边的值
6.把dq中最左端的值加到返回值数组中

class Solution {
    public int[] maxSlidingWindow(int[] nums, int k) {
        int len=nums.length;
        if(nums==null||len==0||k==0){
            return new int[0];
        }
        if(k==1){
            return nums;
        }
        
        Deque<Integer> dq=new LinkedList<Integer>();
        int[] ans=new int[len-k+1];
        for(int r=0;r<len;r++){
            while(!dq.isEmpty()&&nums[dq.peekLast()]<nums[r]){
                dq.pollLast();
            }
            dq.offer(r);
            int l=r-k+1;
            if(l<0){
                continue;
            }
            if(dq.peekFirst()<l){
                dq.pollFirst();
            }
            ans[l]=nums[dq.peekFirst()];
        }
        return ans;
    }
}

76. 最小覆盖子串

https://leetcode.cn/problems/minimum-window-substring/

hard

滑动窗口
1.定义两个数组1个need[]用来存放字串字母出现次数
另一个window[]窗口中需要的字母的次数
2.把need[]先填满
3.遍历填window[],只有需要的才加入，并且
Count++
4.count达到长度说明窗口符合，记录长度和开始位置
5.右移左端点，如果是需要的值需要更新count
 

class Solution {
    public String minWindow(String s, String t) {
        int[] need=new int[128];
        int[] win=new int[128];
        for(int i=0;i<t.length();i++){
            need[t.charAt(i)]++;
        }
        
        int count=0;
        int min=Integer.MAX_VALUE;
        int left=0;
        int ansl=-1;
        for(int r=0;r<s.length();r++){
            char c=s.charAt(r);
            if(need[c]>0){
                win[c]++;
                if(win[c]<=need[c]){
                    count++;
                }
            }
            while(count==t.length()){
                if(min>r-left+1){
                    min=r-left+1;
                    ansl=left;
                }
                char d=s.charAt(left);
                if(need[d]>0){
                    if(need[d]==win[d]){
                        count--;
                    }
                    win[d]--;
                }
                left++;
            }
        }
        return ansl==-1? "":s.substring(ansl,ansl+min);
    }
}

53. 最大子数组和

https://leetcode.cn/problems/maximum-subarray/

mid

动态规划
连续求和利用一个变量记录到当前下标的前面的最大值，max(前面的值+当前值，当前值)，另一个变量记录总的最大值

class Solution {
    public int maxSubArray(int[] nums) {
        int pre=0;int max=nums[0];
        for(int i:nums){
            pre=Math.max(i,pre+i);
            max=Math.max(max,pre);
        }
        return max;
    }
}

56. 合并区间

https://leetcode.cn/problems/merge-intervals/

mid

先排序Arrays.sort,重写Comparator的compare方法
遍历把结果放到List<int[]> ,判断当前的左边和list的最后一个值的右边比较

class Solution {
    public int[][] merge(int[][] intervals) {
        if(intervals.length==0){
            return new int[0][2];
        }
        Arrays.sort(intervals,new Comparator<int[]>(){
            public int compare(int[] interval1, int[] interval2){
                return interval1[0]-interval2[0];
            }
        });
        List<int[]> list= new ArrayList<int[]>();
        for(int i=0;i<intervals.length;i++){
            int L=intervals[i][0];
            int R=intervals[i][1];
            if(list.size()==0 || list.get(list.size()-1)[1]<L){
                list.add(new int[]{L,R});
            }else{
                list.get(list.size()-1)[1]=Math.max(list.get(list.size()-1)[1],R);
            }
        } 
        return list.toArray(new int[list.size()][]);
    }
}

189. 轮转数组

https://leetcode.cn/problems/rotate-array/

mid

使用额外数组
arr[(i+k)%len]=nums[i];
使用System.arraycopy(arr, 0, nums, 0, len);
 
有别的方法可以学习

class Solution {
    public void rotate(int[] nums, int k) {
        int len=nums.length;
        int[] arr=new int[len];
        int index=0;
        for(int i=0;i<len;i++){
            arr[(i+k)%len]=nums[i];
        }
        System.arraycopy(arr, 0, nums, 0, len);
    }
}

238. 除了自身以外数组的乘积

https://leetcode.cn/problems/product-of-array-except-self/

mid

使用左右乘积
维护两个数组分别存放左边·乘积和右边乘积
结果数组为左边乘积乘右边乘积

class Solution {
    public int[] productExceptSelf(int[] nums) {
        int len=nums.length;
        int[] result=new int[len];
        int[] L=new int[len];
        int[] R=new int[len];
        L[0]=1;
        for(int i=1;i<len;i++){
            L[i]=nums[i-1]*L[i-1];
        }
        R[len-1]=1;
        for(int i=len-2;i>=0;i--){
            R[i]=R[i+1]*nums[i+1];
        }
        for(int i=0;i<len;i++){
            result[i]=L[i]*R[i];
        }
        return result;
    }
}
//O(1)空间复杂度
class Solution {
    public int[] productExceptSelf(int[] nums) {
        int len=nums.length;
        int[] res=new int[len];
        res[0]=1;
        for(int i=1;i<len;i++){
            res[i]=res[i-1]*nums[i-1];
        }
        int R=1;
        for(int i=len-1;i>=0;i--){
            res[i]=res[i]*R;
            R*=nums[i];
        }
        return res;
    }
}
 

41. 缺失的第一个正数

https://leetcode.cn/problems/first-missing-positive/

hard

三次遍历
1.把所有小于等于0的值设置为len+1
2.取绝对值num，num小于等于len则把nums[num-1]设置为-|num|
3.遍历找到正数，返回下标+1
4.都没找到则返回len+1
 

class Solution {
    public int firstMissingPositive(int[] nums) {
        int len=nums.length;
        for(int i=0;i<len;i++){
            if(nums[i]<=0){
                nums[i]=len+1;
            }
        }
        for(int i=0;i<len;i++){
            int num=Math.abs(nums[i]);
            if(num<=len){
                nums[num-1] = -Math.abs(nums[num-1]);
            }
        }
        for(int i=0;i<len;i++){
            if(nums[i]>0){
                return i+1;
            }
        }
        return len+1;
    }
}

73. 矩阵置零

https://leetcode.cn/problems/set-matrix-zeroes/

Mid

用两个boolean[]记录对应的行列是否出现0

class Solution {
    public void setZeroes(int[][] matrix) {
        int m=matrix.length;
        int n=matrix[0].length;
        boolean[] row=new boolean[m];
        boolean[] col=new boolean[n];
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(matrix[i][j]==0){
                    row[i]=true;
                    col[j]=true;
                }
            }
        }
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(row[i]||col[j]){
                    matrix[i][j]=0;
                }
            }
        }
    }
}
 

54. 螺旋矩阵

https://leetcode.cn/problems/spiral-matrix/

mid

设置四个值分别是left right top bottom
然后while循环条件l<=r&&t<=b
内部向右向下向左向上依次遍历

class Solution {
    public List<Integer> spiralOrder(int[][] matrix) {
        List<Integer> res= new ArrayList<Integer>();
        if(matrix==null|| matrix.length==0){
            return res;
        }
        int l=0;int r=matrix[0].length-1;
        int t=0;int b=matrix.length-1;
        while(l<=r&&t<=b){
            for(int i=l;i<=r;i++){
                res.add(matrix[t][i]);
            }
            t++;
            if(t>b){
                break;
            }
            for(int i=t;i<=b;i++){
                res.add(matrix[i][r]);
            }
            r--;
            if(r<l){
                break;
            }
            for(int i=r;i>=l;i--){
                res.add(matrix[b][i]);
            }
            b--;
            for(int i=b;i>=t;i--){
                res.add(matrix[i][l]);
            }
            l++;
        }
        return res;
    }
}

48. 旋转图像

https://leetcode.cn/problems/rotate-image/

mid

旋转图像实际是先上下翻转再对角线翻转
1 2 3
4 5 6
7 8 9
 
7 8 9
4 5 6
1 2 3
 
7 4 1
8 5 6
9 6 3

class Solution {
    public void rotate(int[][] matrix) {
        int m=matrix.length;
        int n=matrix[0].length;
        for(int i=0;i<m/2;i++){
            for(int j=0;j<n;j++){
                int temp=matrix[i][j];
                matrix[i][j]=matrix[m-i-1][j];
                matrix[m-i-1][j]=temp;
            }
        }
        for(int i=0;i<m;i++){
            for(int j=i+1;j<n;j++){
                int temp=matrix[i][j];
                matrix[i][j]=matrix[j][i];
                matrix[j][i]=temp;
            }
        }
    }
}

240. 搜索二维矩阵 II

https://leetcode.cn/problems/search-a-2d-matrix-ii/

mid

从右上角开始查找，往下更大，往左更小

class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int m=matrix.length;
        int n=matrix[0].length;
        int x=0;int y=n-1;
        while(x<m&&y>=0){
            if(matrix[x][y]==target){
                return true;
            }else if(matrix[x][y]>target){
                y--;
            }else{
                x++;
            }
        }
        return false;
    }
}

160. 相交链表

https://leetcode.cn/problems/intersection-of-two-linked-lists/

easy

用hashset判断是否存在

public class Solution {
    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        Set<ListNode> visit = new  HashSet<ListNode>();
        ListNode temp=headA;
        while(temp!=null){
            visit.add(temp);
            temp=temp.next;
        }
        temp=headB;
        while(temp!=null){
            if(visit.contains(temp)){
                return temp;
            }
            temp=temp.next;
        }
        return null;
    }
}

206. 反转链表

https://leetcode.cn/problems/reverse-linked-list/

easy

定义
ListNode pre=null;
ListNode cur=head;
while循环直到cur==null
内部交换位置

class Solution {
    public ListNode reverseList(ListNode head) {
        ListNode pre=null;
        ListNode cur=head;
        while (cur!=null) {
            ListNode tmp=cur.next;
            cur.next=pre;
            pre=cur;
            cur=tmp;
        }
        return pre;
    }
}
 

234. 回文链表

https://leetcode.cn/problems/palindrome-linked-list/

easy

加到list 中用双指针判断
有其他方法

class Solution {
    public boolean isPalindrome(ListNode head) {
        List<Integer> vals = new ArrayList<Integer>();
        ListNode temp =head;
        while (head!=null) {
            vals.add(head.val);
            head=head.next;
        }
        int first=0; int end = vals.size()-1;
        while (first<end) {
            if(vals.get(first)!=vals.get(end)){
                return false;
            }
            first++;
            end--;
        }
        return true;
    }
}

141. 环形链表

https://leetcode.cn/problems/linked-list-cycle/

easy

快慢指针
先判断第一个和第二个节点是不是null
Fast=head.next
Slow=head
while只要不相等
因为fast跑的快只要判断fast和fast.next是不是空

public class Solution {
    public boolean hasCycle(ListNode head) {
        if(head==null||head.next==null){
            return false;
        }
        ListNode fast=head.next;
        ListNode slow=head;
        while(fast!=slow){
            if(fast==null||fast.next==null){
                return false;
            }
            slow=slow.next;
            fast=fast.next.next;
        }
        return true;
    }
}

142. 环形链表 II

https://leetcode.cn/problems/linked-list-cycle-ii/

mid

快慢指针，第一遍确定是否有环，第二遍找起始位置

public class Solution {
    public ListNode detectCycle(ListNode head) {
        if(head==null){
            return null;
        }
        ListNode fast=head;
        ListNode slow=head;
        while(fast!=null){
            slow=slow.next;
            if(fast.next!=null){
                fast=fast.next.next;
            }else{
                return null;
            }
            if(fast==slow){
                ListNode ptr=head;
                while(ptr!=slow){
                    ptr=ptr.next;
                    slow=slow.next;
                }
                return ptr;
            }
        }
        return null;
    }
}

21. 合并两个有序链表

https://leetcode.cn/problems/merge-two-sorted-lists/

easy

递归
如果其中一个是null则返回另外一个
哪个小返回哪个，并且让next递归
 

 class Solution {
    public ListNode mergeTwoLists(ListNode l1, ListNode l2) {
        if(l1==null){
            return l2;
        }else if(l2==null){
            return l1;
        }else if(l1.val<l2.val){
            l1.next=mergeTwoLists(l1.next, l2);
            return l1;
        }else{
            l2.next=mergeTwoLists(l1, l2.next);
            return l2;
        }
    }
}

2. 两数相加

https://leetcode.cn/problems/add-two-numbers/

mid

初始化三个变量
ListNode head=null;
ListNode tail=null;
int carry=0;//进位值

class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode head=null;ListNode tail=null;
        int carry=0;
        while(l1!=null||l2!=null){
            int n1= l1!=null? l1.val:0;
            int n2= l2!=null? l2.val:0;
            int sum=n1+n2+carry;
            if(head==null){
                head=tail=new ListNode(sum%10);
            }else{
                tail.next=new ListNode(sum%10);
                tail=tail.next;
            }
            carry=sum/10;
            if(l1!=null){
                l1=l1.next;
            }
            if(l2!=null){
                l2=l2.next;
            }
        }
        if(carry!=0){
            tail.next=new ListNode(carry);
        }
        return head;
    }
}

19. 删除链表的倒数第 N 个结点

https://leetcode.cn/problems/remove-nth-node-from-end-of-list/

mid

先计算长度
定义一个dummy， next指向head

class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        ListNode dummy=new ListNode(0,head);
        int len=0;
        ListNode temp=head;
        while(temp!=null){
            len++;
            temp=temp.next;
        }
        temp=dummy;
        for(int i=1;i<len-n+1;i++){
            temp=temp.next;
        }
        temp.next=temp.next.next;
        return dummy.next;
    }
}

24. 两两交换链表中的节点

https://leetcode.cn/problems/swap-nodes-in-pairs/

mid

先判读是不是没有节点或者只有一个节点（不需要交换）
利用递归

class Solution {
    public ListNode swapPairs(ListNode head) {
        if(head==null||head.next==null){
            return head;
        }
        ListNode newhead=head.next;
        head.next=swapPairs(newhead.next);
        newhead.next=head;
        return newhead;
    }
}

25. K 个一组翻转链表

https://leetcode.cn/problems/reverse-nodes-in-k-group/

hard

 

 
class Solution {
    public ListNode reverseKGroup(ListNode head, int k) {
        if (head == null || head.next == null){
            return head;
        }
        //定义一个假的节点。
        ListNode dummy=new ListNode(0);
        //假节点的next指向head。
        // dummy->1->2->3->4->5
        dummy.next=head;
        //初始化pre和end都指向dummy。pre指每次要翻转的链表的头结点的上一个节点。end指每次要翻转的链表的尾节点
        ListNode pre=dummy;
        ListNode end=dummy;
        while(end.next!=null){
            //循环k次，找到需要翻转的链表的结尾,这里每次循环要判断end是否等于空,因为如果为空，end.next会报空指针异常。
            //dummy->1->2->3->4->5 若k为2，循环2次，end指向2
            for(int i=0;i<k&&end != null;i++){
                end=end.next;
            }
            //如果end==null，即需要翻转的链表的节点数小于k，不执行翻转。
            if(end==null){
                break;
            }
            //先记录下end.next,方便后面链接链表
            ListNode next=end.next;
            //然后断开链表
            end.next=null;
            //记录下要翻转链表的头节点
            ListNode start=pre.next;
            //翻转链表,pre.next指向翻转后的链表。1->2 变成2->1。 dummy->2->1
            pre.next=reverse(start);
            //翻转后头节点变到最后。通过.next把断开的链表重新链接。
            start.next=next;
            //将pre换成下次要翻转的链表的头结点的上一个节点。即start
            pre=start;
            //翻转结束，将end置为下次要翻转的链表的头结点的上一个节点。即start
            end=start;
        }
        return dummy.next;
 
    }
    //链表翻转
    // 例子：   head： 1->2->3->4
    public ListNode reverse(ListNode head) {
         //单链表为空或只有一个节点，直接返回原单链表
        if (head == null || head.next == null){
            return head;
        }
        //前一个节点指针
        ListNode preNode = null;
        //当前节点指针
        ListNode curNode = head;
        //下一个节点指针
        ListNode nextNode = null;
        while (curNode != null){
            nextNode = curNode.next;//nextNode 指向下一个节点,保存当前节点后面的链表。
            curNode.next=preNode;//将当前节点next域指向前一个节点   null<-1<-2<-3<-4
            preNode = curNode;//preNode 指针向后移动。preNode指向当前节点。
            curNode = nextNode;//curNode指针向后移动。下一个节点变成当前节点
        }
        return preNode;
    }
 
}

138. 随机链表的复制

https://leetcode.cn/problems/copy-list-with-random-pointer/

mid

利用hash map 存储，key是原node value是新node，这样不会重复创建
用递归调用回溯

class Solution {
    Map<Node,Node> map=new HashMap<>();
    public Node copyRandomList(Node head) {
        if(head==null){
            return null;
        }
        if(!map.containsKey(head)){
            Node headNew=new Node(head.val);
            map.put(head, headNew);
            headNew.next=copyRandomList(head.next);
            headNew.random=copyRandomList(head.random);
        }
        return map.get(head);
    }
}

148. 排序链表

https://leetcode.cn/problems/sort-list/

mid

归并排序
定义两个方法
1.传入头尾，去除head是空或者只有head的情况，利用快慢指针找中间值，分成两个链表分别递归，然后将递归结果合并
2.定义dummy节点，定义三个tmp指针，哪个小哪个加入，最后谁剩下谁加入

class Solution {
    public ListNode sortList(ListNode head) {
        return sortList(head,null);
    }
    public ListNode sortList(ListNode head,ListNode tail){
        if(head==null){
            return head;
        }
        if(head.next==tail){
            head.next=null;
            return head;
        }
        ListNode fast=head;
        ListNode slow=head;
        while(fast!=tail){
            slow=slow.next;
            fast=fast.next;
            if(fast!=tail){
                fast=fast.next;
            }
        }
        ListNode mid = slow;
        ListNode n1=sortList(head, mid);
        ListNode n2=sortList(mid, tail);
        ListNode md=merge(n1,n2);
        return md;
    }
    public ListNode merge(ListNode head1,ListNode head2){
        ListNode result=new ListNode(0);
        ListNode tmp=result;
        ListNode tmp1=head1;
        ListNode tmp2=head2;
        while (tmp1!=null&&tmp2!=null) {
            if(tmp1.val<tmp2.val){
                tmp.next=tmp1;
                tmp1=tmp1.next;
            }else{
                tmp.next=tmp2;
                tmp2=tmp2.next;
            }
            tmp=tmp.next;
        }
        if(tmp1!=null){
            tmp.next=tmp1;
        }
        if (tmp2!=null) {
            tmp.next=tmp2;
        }
        
        return result.next;
    }
}

23. 合并 K 个升序链表

https://leetcode.cn/problems/merge-k-sorted-lists/

hard

最小堆


class Solution {
    public ListNode mergeKLists(ListNode[] lists) {
        if(lists==null||lists.length==0){
            return null;
        }
        PriorityQueue<ListNode> heap=new PriorityQueue<>((a,b)->(a.val-b.val));
        for(ListNode node:lists){
            if(node!=null){
                heap.offer(node);
            }          
        }
        ListNode dummy=new ListNode();
        ListNode tail=dummy;
        while(!heap.isEmpty()){
            ListNode node=heap.poll();
            tail.next=node;
            tail=tail.next;
            if(node.next!=null){
                heap.offer(node.next);
            }
        }
        return dummy.next;
    }
}

146. LRU 缓存

https://leetcode.cn/problems/lru-cache/

mid

双向链表和hashmap
先实现addToHead removeNode moveTohead removeTail

 class LRUCache {
    class DLinkedNode{
        int val;
        int key;
        DLinkedNode pre;
        DLinkedNode next;
        public DLinkedNode(){}
        public DLinkedNode(int _key,int _val){
            key=_key;
            val=_val;
        }
    }
    private Map<Integer,DLinkedNode> cache=new HashMap<>();
    private int size;
    private int capacity;
    private DLinkedNode head,tail;
    public LRUCache(int capacity) {
        this.capacity=capacity;
        this.size=0;
        head=new DLinkedNode();
        tail=new DLinkedNode();
        head.next=tail;
        tail.next=head;
    }
    
    public int get(int key) {
        DLinkedNode node=cache.get(key);
        if(node==null){
            return -1;
        }
        moveToHead(node);
        return node.val;
    }
    
    public void put(int key, int value) {
        DLinkedNode node=cache.get(key);
        if(node==null){
            DLinkedNode newNode=new DLinkedNode(key, value);
            cache.put(key, newNode);
            addToHead(newNode);
            size++;
            if(size>capacity){
                DLinkedNode tail= removeTail();
                cache.remove(tail.key);
                size--;
            }
        }else{
            node.val=value;
            moveToHead(node);
        }
    }
    private void addToHead(DLinkedNode node){
        node.next=head.next;
        node.pre=head;
        node.next.pre=node;
        head.next=node;
    }
    private void removeNode(DLinkedNode node){
        node.pre.next=node.next;
        node.next.pre=node.pre;
    }
    private void moveToHead(DLinkedNode node){
        removeNode(node);
        addToHead(node);
    }
    private DLinkedNode removeTail(){
        DLinkedNode pre=tail.pre;
        removeNode(pre);
        return pre;
    }
}

94. 二叉树的中序遍历

https://leetcode.cn/problems/binary-tree-inorder-traversal/

easy

递归
非递归利用栈

class Solution {
    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> list=new ArrayList<>();
        order(root, list);
        return list;
    }
    public void order(TreeNode root,List<Integer> list){
        if(root==null){
            return;
        }
        order(root.left, list);
        list.add(root.val);
        order(root.right, list);
    }
}
 
//非递归
class Solution {
    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> list=new ArrayList<>();
        Deque<TreeNode> dq=new LinkedList<>();
        while(root!=null || !dq.isEmpty()){
            while(root!=null){
                dq.push(root);
                root=root.left;
            }
            TreeNode node=dq.pop();
            list.add(node.val);
            root=node.right;
        }
        return list;
    }
}
 

104. 二叉树的最大深度

https://leetcode.cn/problems/maximum-depth-of-binary-tree/

easy

递归

class Solution {
    public int maxDepth(TreeNode root) {
        if(root==null){
            return 0;
        }
        int l=maxDepth(root.left)+1;
        int r=maxDepth(root.right)+1;
        return l>r?l:r;
    }
}

226. 翻转二叉树

https://leetcode.cn/problems/invert-binary-tree/

easy

递归

class Solution {
    public TreeNode invertTree(TreeNode root) {
        if(root==null){
            return null;
        }
        TreeNode L=invertTree(root.left);
        TreeNode R=invertTree(root.right);
        root.left=R;
        root.right=L;
        return root;
    }
}

101. 对称二叉树

https://leetcode.cn/problems/symmetric-tree/

easy

递归

class Solution {
    public boolean isSymmetric(TreeNode root) {
        return check(root.left,root.right);
    }
    public boolean check(TreeNode left,TreeNode right){
        if(left==null&&right==null){
            return true;
        }
        if(left==null||right==null){
            return false;
        }
        return left.val==right.val&&check(left.left,right.right)&&check(right.left,left.right);
    }
}

543. 二叉树的直径

https://leetcode.cn/problems/diameter-of-binary-tree/

easy

递归
用一个数计最大值

class Solution {
    int ans;
    public int diameterOfBinaryTree(TreeNode root) {
        ans=1;
        depth(root);
        return ans-1;
    }
    public int depth(TreeNode node){
        if(node==null){
            return 0;
        }
        int L=depth(node.left);
        int R=depth(node.right);
        ans=Math.max(ans,L+R+1);
        return Math.max(L,R)+1;
    }
}

102. 二叉树的层序遍历

https://leetcode.cn/problems/binary-tree-level-order-traversal/

mid

广度优先
用Queue放一层数据

class Solution {
    public List<List<Integer>> levelOrder(TreeNode root) {
        List<List<Integer>> res=new ArrayList<List<Integer>>();
        if(root==null){
            return res;
        }
        Queue<TreeNode> queue=new LinkedList<>();
        queue.offer(root);
        while(!queue.isEmpty()){
            List<Integer> list=new ArrayList<>();
            int size=queue.size();
            for(int i=0;i<size;i++){
                TreeNode node= queue.poll();
                list.add(node.val);
                if(node.left!=null){
                    queue.offer(node.left);
                }
                if(node.right!=null){
                    queue.offer(node.right);
                }
            }
            res.add(list);
        }
        return res;
    }
}

108. 将有序数组转换为二叉搜索树

https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/

easy

二分法递归
定义一个方法接收数组和左右下标
 

class Solution {
    public TreeNode sortedArrayToBST(int[] nums) {
       return sort(nums,0,nums.length-1);
    }
    public TreeNode sort(int[]nums,int left,int right){
        if(left>right){
            return null;
        }
        int mid=(left+right)/2;
        TreeNode root=new TreeNode(nums[mid]);
        root.left= sort(nums,left,mid-1);
        root.right= sort(nums,mid+1,right);
        return root;
    }
}

98. 验证二叉搜索树

https://leetcode.cn/problems/validate-binary-search-tree/

mid

递归

class Solution {
    public boolean isValidBST(TreeNode root) {
        return isValidBST(root,Long.MIN_VALUE,Long.MAX_VALUE);
    }
    public boolean isValidBST(TreeNode root,long lower,long top){
        if(root==null){
            return true;
        }
        if(root.val<=lower||root.val>=top){
            return false;
        }
        return isValidBST(root.left,lower,root.val)&&isValidBST(root.right,root.val,top);
    }
}

230. 二叉搜索树中第 K 小的元素

https://leetcode.cn/problems/kth-smallest-element-in-a-bst/

mid

利用中序遍历查找
利用栈迭代查找

class Solution {
    public int kthSmallest(TreeNode root, int k) {
        Deque<TreeNode> dq=new LinkedList<>();
        while(root!=null||!dq.isEmpty()){
            while(root!=null){
                dq.push(root);
                root=root.left;
            }
            root=dq.pop();
            k--;
            if(k==0){
                break;
            }
            root=root.right;
        }
        return root.val;
    }
}

199. 二叉树的右视图

https://leetcode.cn/problems/binary-tree-right-side-view/

mid

层序遍历取每层最尾部的

class Solution {
    public List<Integer> rightSideView(TreeNode root) {
        List<Integer> res=new ArrayList<>();
        if(root==null){
            return res;
        }
        Deque<TreeNode> dq=new LinkedList<>();
        dq.add(root);
        while(!dq.isEmpty()){
            int size=dq.size();
            res.add(dq.peekLast().val);
            for(int i=0;i<size;i++){
                TreeNode node=dq.poll();
                if(node.left!=null){
                    dq.add(node.left);
                }
                if(node.right!=null){
                    dq.add(node.right);
                }
            }
        }
        return res;
    }
}

114. 二叉树展开为链表

https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/

mid

寻找前驱节点
定义当前节点,
寻找左节点的最右节点,(前驱节点)
把当前节点右子树设为前驱节点的右子树
当前节点左子树改为当前节点右子树
当前节点左子树置为空
当前节点右移

class Solution {
    public void flatten(TreeNode root) {
        TreeNode cur=root;
        while(cur!=null){
            if(cur.left!=null){
                TreeNode next=cur.left;
                TreeNode pre=next;
                while(pre.right!=null){
                    pre=pre.right;
                }
                pre.right=cur.right;
                cur.left=null;
                cur.right=next;
            }
            cur=cur.right;
        }
    }
}

105. 从前序与中序遍历序列构造二叉树

https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

mid

用hashmap记录(值,中序遍历下标)
递归传入两个数组和下标范围
 
因为先序遍历第一个就是根节点的值
用值取得到中序遍历的下标
得到左子树的大小
递归生成左右子树
 

class Solution {
    private Map<Integer,Integer> map=new HashMap<>();
    public TreeNode buildTree(int[] preorder, int[] inorder) {
        int len=preorder.length;
        for(int i=0;i<len;i++){
            map.put(inorder[i],i);
        }
        return buildTree(preorder,inorder,0,len-1,0,len-1);
    }
    public TreeNode buildTree(int[] preorder, int[] inorder,int preorder_left,int preorder_rigth,int inorder_left,int inorder_right){
        if(preorder_left>preorder_rigth){
            return null;
        }
        int root_val=preorder[preorder_left];
        int inorder_root=map.get(root_val);
        int left_size=inorder_root-inorder_left;
        TreeNode root=new TreeNode(root_val);
        root.left=buildTree(preorder,inorder,preorder_left+1,preorder_left+left_size,inorder_left,inorder_root-1);
        root.right=buildTree(preorder,inorder,preorder_left+left_size+1,preorder_rigth,inorder_root+1,inorder_right);
        return root;
    }

437. 路径总和 III

https://leetcode.cn/problems/path-sum-iii/

mid

递归
递归每个节点作为起点有几个结果
 
//有时间On方法

class Solution {
    public int pathSum(TreeNode root, int targetSum) {
        if(root==null){
            return 0;
        }
        int res=rootSum(root,targetSum);
        res+=pathSum(root.left,targetSum);
        res+=pathSum(root.right,targetSum);
        return res;
    }
    public int rootSum(TreeNode root, long targetSum) {
        if(root==null){
            return 0;
        }
        long root_val=root.val;
        int res=0;
        if(root_val==targetSum){
            res++;
        }
        res+=rootSum(root.left,targetSum-root_val);
        res+=rootSum(root.right,targetSum-root_val);
        return res;
    }
}
//时间复杂度O(n)
class Solution {
    private Map<Long,Integer> map=new HashMap<>();
    public int pathSum(TreeNode root, int targetSum) {
        map.put(0L,1);
        return dfs(root,0,targetSum);
    }
    public int dfs(TreeNode root, long cur, int targetSum) {
        if(root==null){
            return 0;
        }
        cur+=root.val;
        int res=map.getOrDefault(cur-targetSum,0);
        map.put(cur,map.getOrDefault(cur,0)+1);
        res+=dfs(root.left,cur,targetSum);
        res+=dfs(root.right,cur,targetSum);
        map.put(cur,map.getOrDefault(cur,0)-1);
        return res;
    }
}
 

236. 二叉树的最近公共祖先

https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/

mid

用dfs
定义一个全局遍历res
dfs内部查找子树是否包含p或q
如果都包含,或者包含一个另一个是当前节点则更新res
否则返回是否包含一个
 

class Solution {
    TreeNode res;
    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        dfs(root,p,q);
        return res;
    }
    public boolean dfs(TreeNode root,TreeNode p,TreeNode q){
        if(root==null){
            return false;
        }
        boolean lres=dfs(root.left,p,q);
        boolean rres=dfs(root.right,p,q);
        if(lres&&rres||(p.val==root.val||q.val==root.val)&&(rres||lres)){
            res=root;
        }
        return rres||lres||root.val==p.val||root.val==q.val;
    }
}

124. 二叉树中的最大路径和

https://leetcode.cn/problems/binary-tree-maximum-path-sum/

hard

递归
用全局变量记录最大和
分别求左右最大和
计算当前和左右相加
返回当前和左右最大相加

class Solution {
    int maxSum=Integer.MIN_VALUE;
    public int maxPathSum(TreeNode root) {
        maxGain(root);
        return maxSum;
    }
    public int maxGain(TreeNode root) {
        if(root==null){
            return 0;
        }
        int leftMax=Math.max(maxGain(root.left),0);
        int rightMax=Math.max(maxGain(root.right),0);
        maxSum=Math.max(maxSum, leftMax+rightMax+root.val);
        return root.val+Math.max(leftMax,rightMax);
    }
}

200. 岛屿数量

https://leetcode.cn/problems/number-of-islands/

mid

深度优先
当遇到1时用深度优先遍历让上下左右都为0

class Solution {
    public int numIslands(char[][] grid) {
        if(grid==null||grid.length==0){
            return 0;
        }
        int m=grid.length;
        int n=grid[0].length;
        int num=0;
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(grid[i][j]=='1'){
                    num++;
                    dfs(grid,i,j);
                }
            }
        }
        return num;
    }
    public void dfs(char[][] grid,int i,int j){
        int m=grid.length;
        int n=grid[0].length;
        if(i<0||j<0||i>=m||j>=n||grid[i][j]=='0'){
            return;
        }
        grid[i][j]='0';
        dfs(grid,i-1,j);
        dfs(grid,i+1,j);
        dfs(grid,i,j-1);
        dfs(grid,i,j+1);
    }
}

994. 腐烂的橘子

https://leetcode.cn/problems/rotting-oranges/

mid

定义两个数组dx dy用来指定上下左右
先遍历一遍记录fresh数量并把烂橘子加入队列
 
只要还有fresh,并且队列里有烂橘子就遍历
遍历队列长度
每个烂橘子对上下左右都判断,新鲜橘子变烂橘子
 

class Solution {
    public int orangesRotting(int[][] grid) {
        int[] dx={-1,1,0,0};
        int[] dy={0,0,-1,1};
        int step=0;
        int fresh=0;
        int row=grid.length;
        int col=grid[0].length;
        Queue<int[]> queue=new ArrayDeque<>();
        for(int i=0;i<row;i++){
            for(int j=0;j<col;j++){
                if(grid[i][j]==1){
                    fresh++;
                }
                if(grid[i][j]==2){
                    queue.offer(new int[]{i,j});
                }
            }          
        }
        while(fresh>0&&!queue.isEmpty()){
            step++;
            int size=queue.size();
            for(int i=0;i<size;i++){
                int[] poll=queue.poll();
                for(int j=0;j<4;j++){
                    int x=poll[0]+dx[j];
                    int y=poll[1]+dy[j];
                    if((x>=0&&x<row)&&(y>=0&&y<col)&&grid[x][y]==1){
                        grid[x][y]=2;
                        queue.offer(new int[]{x,y});
                        fresh--;
                    }
                }
            }
        }
        if(fresh>0){
            return -1;
        }else{
            return step;
        }
    }
}

207. 课程表

https://leetcode.cn/problems/course-schedule/

mid

定义List<List<Integer>> edges 存储依赖关系
int[] visited存储访问信息0没访问1访问中2,访问过;
valid记录是否有环
 

class Solution {
    List<List<Integer>> edges;
    int[] visited;
    boolean valid=true;
    public boolean canFinish(int numCourses, int[][] prerequisites) {
        edges=new ArrayList<List<Integer>>();
        for(int i=0;i<numCourses;i++){
            edges.add(new ArrayList<Integer>());
        }
        visited=new int[numCourses];
        for(int[] info: prerequisites){ 
            edges.get(info[1]).add(info[0]);
        }
        for(int i=0;i<numCourses&&valid;i++){
            if(visited[i]==0){
                dfs(i);
            }
        }
        return valid;
    }
    public void dfs(int i){
        visited[i]=1;
        for(int v:edges.get(i)){
            if(visited[v]==0){
                dfs(v);
                if(!valid){
                    return;
                }
            }else if (visited[v] == 1) {
                valid=false;
                return;
            }
            
        }
        visited[i]=2;
    }
}

208. 实现 Trie (前缀树)

https://leetcode.cn/problems/implement-trie-prefix-tree/

mid

定义Trie[] children; 用来存储下一个字母长度26，位置代表字母是哪个
isend记录是否是一个单词的结尾

class Trie {
    Trie[] children;
    boolean isEnd;
    public Trie() {
        children=new Trie[26];
        isEnd=false;
    }
    
    public void insert(String word) {
        Trie node=this;
        int len=word.length();
        for(int i=0;i<len;i++){
            char c=word.charAt(i);
            int index=c-'a';
            if(node.children[index]==null){
                node.children[index]=new Trie();
            }
            node=node.children[index];
        }
        node.isEnd=true;
    }
    
    public boolean search(String word) {
        Trie node= searchPrefix(word);
        return node!=null&&node.isEnd==true;
    }
    
    public boolean startsWith(String prefix) {
        return searchPrefix(prefix)!=null;
    }
    public Trie searchPrefix(String prefix) {
        Trie node=this;
        int len=prefix.length();
        for(int i=0;i<len;i++){
            char c=prefix.charAt(i);
            int index=c-'a';
            if(node.children[index]==null){
                return null;
            }
            node=node.children[index];
        }
        return node;
    }
}

46. 全排列

https://leetcode.cn/problems/permutations/

mid

用ArrayList操作nums数组
用backtrack方法
Collections.swap方法交换位置
递归
交换回来

class Solution {
    public List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> res=new ArrayList<>();
        List<Integer> output=new ArrayList<Integer>();
        for(int num:nums){
            output.add(num);
        }
        backtrack(output,res,0,nums.length);
        return res;
    }
    public void backtrack(List<Integer> output,List<List<Integer>> res,int index,int len){
        if(index==len){
            res.add(new ArrayList<Integer>(output));
            return;
        }
        for(int i=index;i<len;i++){
            Collections.swap(output,i,index);
            backtrack(output,res,index+1,len);
            Collections.swap(output,i,index);
        }
    }
}

78. 子集

https://leetcode.cn/problems/subsets/

mid

回溯
递归方法传入下标；
选择加入list递归
选择不加入list 递归

class Solution {
    List<List<Integer>> res=new ArrayList<List<Integer>>();
    List<Integer> list=new ArrayList<Integer>();
    public List<List<Integer>> subsets(int[] nums) {
        dfs(0,nums);
        return res;
    }
    public void dfs(int i,int[] nums){
        if(nums.length==i){
            res.add(new ArrayList<Integer>(list));
            return;
        }
        list.add(nums[i]);
        dfs(i+1,nums);
        list.remove(list.size()-1);
        dfs(i+1,nums);
    }
}

17. 电话号码的字母组合

https://leetcode.cn/problems/letter-combinations-of-a-phone-number/

mid

定义
Map<Character,String> map = new HashMap<Character,String>(){{
            put('2',"abc");
            put('3', "def");
            put('4', "ghi");
            put('5', "jkl");
            put('6', "mno");
            put('7', "pqrs");
            put('8', "tuv");
            put('9', "wxyz");
        }};
存储每个按键对应的字母
利用回溯拼接stringbuffer

class Solution {
    public List<String> letterCombinations(String digits) {
        List<String> res=new ArrayList<>();
        if(digits==null||digits.length()==0){
            return res;
        }
        Map<Character,String> map = new HashMap<Character,String>(){{
            put('2',"abc");
            put('3', "def");
            put('4', "ghi");
            put('5', "jkl");
            put('6', "mno");
            put('7', "pqrs");
            put('8', "tuv");
            put('9', "wxyz");
        }};
        backtrack(digits,res,map,0,new StringBuffer());
        return res;
    }
    public void backtrack(String digits,List<String> res,Map<Character,String> map,int index,StringBuffer str){
        if(digits.length()==index){
            res.add(str.toString());
            return;
        }
        char c=digits.charAt(index);
        String s=map.get(c);
        for(int i=0;i<s.length();i++){
            str.append(s.charAt(i));
            backtrack(digits,res,map,index+1,str);
            str.deleteCharAt(index);
        }
    }
}

 39. 组合总和

  https://leetcode.cn/problems/combination-sum/

 mid

 定义dfs
Target==0为退出条件
 

class Solution {
   List<List<Integer>> res=new ArrayList<List<Integer>>();
    List<Integer> list= new ArrayList<Integer>();
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        dfs(candidates,target,0);
        return res;
    }
    public void dfs(int[] candidates, int target,int index){
        if(index==candidates.length){
            return;
        }
        if(target==0){
            res.add(new ArrayList<>(list));
            return;
        }
        dfs(candidates, target, index+1);
        if(candidates[index]<=target){
            list.add(candidates[index]);
            dfs(candidates, target-candidates[index], index);
            list.remove(list.size()-1);
        }
    }
}

22. 括号生成

https://leetcode.cn/problems/generate-parentheses/

mid

回溯
传入左括号和右括号数量，以及括号数n
判断open<n和close<open

 
class Solution {
    public List<String> generateParenthesis(int n) {
        List<String> res=new ArrayList<>();
        backtrack(res, 0, 0, n, new StringBuffer());
        return res;
    }
    public void backtrack(List<String> res,int open,int close,int n,StringBuffer str){
        if(str.length()==n*2){
            res.add(str.toString());
            return;
        }
        if(open<n){
            str.append('(');
            backtrack(res, open+1, close, n, str);
            str.deleteCharAt(str.length()-1);
        }
        if(close<open){
            str.append(')');
            backtrack(res, open, close+1, n, str);
            str.deleteCharAt(str.length()-1);
        }
    }
}

79. 单词搜索

https://leetcode.cn/problems/word-search/

mid

生成一个boolean[][] visited 用来记录是否已占有
遍历所有位置为起点
 
回溯函数
判断当前位置是不是需要的字母
判断是否到word长度
定义int[][] pos={{0,1},{0,-1},{1,0},{-1,0}};
遍历上下左右
判断是否合法
判断是否没访问
递归
如果是true则break
 

class Solution {
    public boolean exist(char[][] board, String word) {
        int m=board.length;
        int n=board[0].length;
        boolean[][] visited=new boolean[m][n];
        boolean res=false;
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                res=check(board, visited,word, i, j, 0);
                if(res){
                    return res;
                }
            }
        }
        return res;
    }
    public boolean check(char[][] board,boolean[][] visited,String word,int i,int j,int index){
        if(board[i][j]!=word.charAt(index)){
            return false;
        }else if(index==word.length()-1){
            return true;
        }
        boolean res=false;
        int[][] pos={{0,1},{0,-1},{1,0},{-1,0}};
        visited[i][j]=true;
        for(int[] po:pos){
            int newi=i+po[0]; int newj=j+po[1];
            if(newi>=0&&newi<board.length&&newj>=0&&newj<board[0].length){
                if(!visited[newi][newj]){
                    if(backtrack(board,word,index+1,newi,newj)){
                        res=true;
                        break;
                    }
                }
            }
        }
        visited[i][j]=false;
        return res;
    }
}

131. 分割回文串

https://leetcode.cn/problems/palindrome-partitioning/

mid

利用一个二维数组下标 i和j表示字符串i到j是否回文
由于i到j那么j一定大于等于I
用Arrays.fill把二维数组全部填充为true；
由于[I,j]是否回文和[i+1][j-1]有关，所以i从大到小更新二维数组

class Solution {
    List<List<String>> res=new ArrayList<List<String>>();
    List<String> ans=new ArrayList<>();
    int len;
    boolean f[][];
    public List<List<String>> partition(String s) {
        len=s.length();
        f=new boolean[len][len];
        for(int i=0;i<len;i++){
            Arrays.fill(f[i],true);
        }
        for(int i=len-1;i>=0;i--){
            for(int j=i+1;j<len;j++){
                f[i][j]=(s.charAt(i)==s.charAt(j))&&f[i+1][j-1];
            }
        }
        dfs(s,0);
        return res;
    }
    public void dfs(String s,int index){
        if(index==s.length()){
            res.add(new ArrayList<String>(ans));
            return;
        }
        for(int i=index;i<len;i++){
            if(f[index][i]){
                ans.add(s.substring(index,i+1));
                dfs(s, i+1);
                ans.remove(ans.size()-1);
            }
        }
    }
}

51. N 皇后

https://leetcode.cn/problems/n-queens/

hard

回溯
用int[] 存储每一行哪一列有皇后
三个Set 风别存储列和正副对角线

class Solution {
    List<List<String>> res=new ArrayList<>();
    public List<List<String>> solveNQueens(int n) {
        int[] queen=new int[n];
        Arrays.fill(queen,-1);
        Set<Integer> col=new HashSet<>();
        Set<Integer> diagonals1=new HashSet<>();
        Set<Integer> diagonals2=new HashSet<>();
        backtrack(queen,col,diagonals1,diagonals2,n,0);
        return res;
    }
    public void backtrack(int[] queen,Set<Integer> col,Set<Integer> diagonals1,Set<Integer> diagonals2,int n,int row){
        if(row==n){
            List<String> ans=generateBoard(queen,n);
            res.add(ans);
            return;
        }
        for(int i=0;i<n;i++){
            if(col.contains(i)) continue;
            int diagonal1=row-i;
            if(diagonals1.contains(diagonal1)) continue;
            int diagonal2=row+i;
            if(diagonals2.contains(diagonal2)) continue;
            queen[row]=i;
            col.add(i);
            diagonals1.add(diagonal1);
            diagonals2.add(diagonal2);
            backtrack(queen,col,diagonals1,diagonals2,n,row+1);
            queen[row]=-1;
            col.remove(i);
            diagonals1.remove(diagonal1);
            diagonals2.remove(diagonal2);
        }
        
    }
    public List<String> generateBoard(int[] queen,int n){
        List<String> res=new ArrayList<>();
        for(int i=0;i<n;i++){
            char[] ch=new char[n];
            Arrays.fill(ch,'.');
            ch[queen[i]]='Q';
            res.add(new String(ch));
        }
        return res;
    }
}

35. 搜索插入位置

https://leetcode.cn/problems/search-insert-position/

easy

二分查找
用一个额外变量记录

class Solution {
    public int searchInsert(int[] nums, int target) {
        int l=0;int r=nums.length-1; 
        int ans=nums.length;
        while(l<=r){
            int mid=l+(r-l)/2;
            if(nums[mid]>=target){
                r=mid-1;
                ans=mid;
            }else{
                l=mid+1;
            }
        }
        return ans;
    }
}

74. 搜索二维矩阵

https://leetcode.cn/problems/search-a-2d-matrix/

mid

二分查找
mid/n mid%n

class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int m=matrix.length;
        int n=matrix[0].length;
        int left=0;int right=m*n-1;
        while(left<=right){
            int mid=left+(right-left)/2;
            int cur=matrix[mid/n][mid%n];
            if(cur==target){
                return true;
            }else if(cur>target){
                right=mid-1;
            }else{
                left=mid+1;
            }
        }
        return false;
    }
}

34. 在排序数组中查找元素的第一个和最后一个位置

https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/

mid

写一个递归方法，带参数boolean lower
二分查找
如果lower==true，那么即便nums[mid]=target,right也要左移
 

class Solution {
    public int[] searchRange(int[] nums, int target) {
        int l=search(nums,target,true);
        int r=search(nums,target,false)-1;
        if(l<=r&&r<nums.length&&nums[l]==target&&nums[r]==target){
            return new int[]{l,r};
        }
        return new int[]{-1,-1};
    }
    public int search(int[] nums,int target,boolean lower){
        int l=0;int r=nums.length-1; int res=nums.length;
        while(l<=r){
            int mid=l+(r-l)/2;
            if(nums[mid]>target||(lower&&nums[mid]>=target)){
                r=mid-1;
                res=mid;
            }else{
                l=mid+1;
            }
        }
        return res;
    }
}

33. 搜索旋转排序数组

https://leetcode.cn/problems/search-in-rotated-sorted-array/

mid

判断长度为0和1特殊处理
二分查找
分类讨论
判断是否大于nums[0],决定是在那根斜向上
判断target是否在num[len]/nums[0] 和nums[mid]之间

 
class Solution {
    public int search(int[] nums, int target) {
        int len=nums.length;
        if(len==0){
            return -1;
        }
        if(len==1){
            return nums[0]==target?0:-1;
        }
        int l=0;int r=len-1;
        while(l<=r){
            int mid=l+(r-l)/2;
            if(nums[mid]==target){
                return mid;
            }
            if(nums[0]<=nums[mid]){
                if(target>=nums[0]&&nums[mid]>target){
                    r=mid-1;
                }else{
                    l=mid+1;
                }
            }else{
                if(target<=nums[len-1]&&target>nums[mid]){
                    l=mid+1;
                }else{
                    r=mid-1;
                }
            }
        }
        return -1;
    }
}

153. 寻找旋转排序数组中的最小值

https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/

mid

二分查找
l<r
mid位置和r位置比较

class Solution {
    public int findMin(int[] nums) {
        int l=0;int r=nums.length-1;
        while(l<r){
            int mid=l+(r-l)/2;
            if(nums[mid]<nums[r]){
                r=mid;
            }else{
                l=mid+1;
            }
        }
        return nums[l];
    }
}

4. 寻找两个正序数组的中位数

https://leetcode.cn/problems/median-of-two-sorted-arrays/

hard

先递归，让前一个参数长度更短
 

class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
        if(nums1.length>nums2.length){
            return findMedianSortedArrays(nums2,nums1);
        }
        int m=nums1.length;
        int n=nums2.length;
        int mid1=0;
        int mid2=0;
        int l=0,r=m;
        while(l<=r){
            int i=l+(r-l)/2;
            int j=(m+n+1)/2-i;
            int nums_i_before= (i==0? Integer.MIN_VALUE:nums1[i-1]);
            int nums_i_after=(i==m? Integer.MAX_VALUE:nums1[i]);
            int nums_j_before=(j==0? Integer.MIN_VALUE:nums2[j-1]);
            int nums_j_after=(j==n? Integer.MAX_VALUE:nums2[j]);
            if(nums_i_before<=nums_j_after){
                mid1=Math.max(nums_i_before,nums_j_before);
                mid2=Math.min(nums_i_after,nums_j_after);
                l=i+1;
            }else{
                r=i-1;
            }
        }
        return (m+n)%2==0? (mid1+mid2)/2.0:mid1;
    }
}

20. 有效的括号

https://leetcode.cn/problems/valid-parentheses/

easy

用栈

class Solution {
    public boolean isValid(String s) {
        char[] ch=s.toCharArray();
        Deque<Character> stack=new LinkedList<>();
        for(int i=0;i<s.length();i++){
            if(ch[i]=='('||ch[i]=='{'||ch[i]=='['){
                stack.push(ch[i]);
            }
            if(ch[i]==')'||ch[i]=='}'||ch[i]==']'){
                if(stack.isEmpty()){
                    return false;
                }
                char tmp=stack.pop();
                if((tmp=='('&&ch[i]!=')')||(tmp=='{'&&ch[i]!='}')||(tmp=='['&&ch[i]!=']')){
                    return false;
                }
            }
        }
        if(!stack.isEmpty()){
            return false;
        }else{
            return true;
        }
    }
}

155. 最小栈

https://leetcode.cn/problems/min-stack/

mid

定义两个栈，一个用来辅助

class MinStack {
    Deque<Integer> stack;
    Deque<Integer> mini;
    public MinStack() {
        stack=new LinkedList<>();
        mini=new LinkedList<>();
        mini.push(Integer.MAX_VALUE);
    }
    
    public void push(int val) {
        stack.push(val);
        mini.push(Math.min(mini.peek(),val));
    }
    
    public void pop() {
        stack.pop();
        mini.pop();
    }
    
    public int top() {
        return stack.peek();
    }
    
    public int getMin() {
        return mini.peek();
    }
}

394. 字符串解码

https://leetcode.cn/problems/decode-string/

mid



class Solution {
    public String decodeString(String s) {
        Deque<Integer> st1=new LinkedList<>();
        Deque<String> st2=new LinkedList<>();
        char[] ch=s.toCharArray();
        int k=0;
        String curString="";
        for(int i=0;i<ch.length;i++){
            char c=ch[i];
            if(Character.isDigit(c)){
                k=k*10+(c-'0');
            }else if(c=='['){
                st1.push(k);
                k=0;
                st2.push(curString);
                curString="";
            }else if(c==']'){
                int count=st1.pop();
                StringBuilder temp=new StringBuilder(st2.pop());
                for(int j=0;j<count;j++){
                    temp.append(curString);
                }
                curString=temp.toString();
            }else{
                curString+=c;
            }
        }
        return curString;
    }
}

739. 每日温度

https://leetcode.cn/problems/daily-temperatures/

mid

利用栈

class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int[] res=new int[temperatures.length];
        Deque<Integer> dq=new LinkedList<>();
        for(int i=0;i<temperatures.length;i++){
            int temperature = temperatures[i];
            while(!dq.isEmpty()&&temperature>temperatures[dq.peek()]){
                int pre=dq.pop();
                res[pre]=i-pre;
            }
            dq.push(i);
        }
        return res;
    }
}

84. 柱状图中最大的矩形

https://leetcode.cn/problems/largest-rectangle-in-histogram/

hard

单调栈
用两个数组记录i位置左边和右边比i位置矮的下标
while判断栈顶更大则pop
面积heights[i]*(right[i]-left[i]-1)

class Solution {
    public int largestRectangleArea(int[] heights) {
        int len=heights.length;
        int[] left=new int[len];
        int[] right=new int[len];
        Arrays.fill(right,len);
        Deque<Integer> stack=new LinkedList<>();
        for(int i=0;i<len;i++){
            while(!stack.isEmpty()&&heights[stack.peek()]>heights[i]){
                right[stack.peek()]=i;
                stack.pop();
            }
            left[i]= stack.isEmpty()? -1:stack.peek();
            stack.push(i);
        }
        int ans=0;
        for(int i=0;i<len;i++){
            ans=Math.max(ans,heights[i]*(right[i]-left[i]-1));
        }
        return ans;
    }
}

215. 数组中的第K个最大元素

https://leetcode.cn/problems/kth-largest-element-in-an-array/

mid

快速排序


class Solution {
    public int findKthLargest(int[] nums, int k) {
        return quickselect(nums,0,nums.length-1,nums.length-k);
    }
    public int quickselect(int[] nums,int l,int r, int k){
	     //退出条件
        if(l==r){
            return nums[k];
        }
	    //x为参考
        int x=nums[l];int i=l-1;int j=r+1;
        while(i<j){
	   //寻找大于x和小于x的值交换位置
            do{
                i++;
            }while(nums[i]<x);
            do{
                j--;
            }while(nums[j]>x);
            if(i<j){
                int temp=nums[i];
                nums[i]=nums[j];
                nums[j]=temp;
            }
        }
	    //j的左边都小于等于j位置右边都大于j位置
        if(k<=j){
            return quickselect(nums,l,j,k);
        }else{
            return quickselect(nums,j+1,r,k);
        }
    }
}

347. 前 K 个高频元素

https://leetcode.cn/problems/top-k-frequent-elements/

mid

用map记录每个值出现的次数
用PriorityQueue 记录k个出现次数最多的值
PriorityQueue 升序


class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        Map<Integer,Integer> map=new HashMap<>();
        for(int i=0;i<nums.length;i++){
            map.put(nums[i],map.getOrDefault(nums[i],0)+1);
        }
        PriorityQueue<int[]> queue= new PriorityQueue<int[]>(new Comparator<int[]>(){
            public int compare(int[] m,int[] n){
                return m[1]-n[1];
            }
        });
        for(Map.Entry<Integer,Integer> entry:map.entrySet()){
            int num=entry.getKey();int count=entry.getValue();
            if(queue.size()!=k){
                queue.offer(new int[]{num,count});
            }else{
                if(queue.peek()[1]<count){
                    queue.poll();
                    queue.offer(new int[]{num,count});
                }
            }
        }
        int[] res=new int[k];
        for(int i=0;i<k;i++){
            res[i]=queue.poll()[0];
        }
        return res;
    }
}

295. 数据流的中位数

https://leetcode.cn/problems/find-median-from-data-stream/

hard

定义两个优先队列，一个存小于中位数一个存大于中位数
保持min=max或min=max+1
当值小于min中的最大值则加入min，但是长度过长则取出最大值加入max
Else…..

class MedianFinder {
    PriorityQueue<Integer> min;
    PriorityQueue<Integer> max;
    public MedianFinder() {
        min=new PriorityQueue<Integer>((a,b)->(b-a));
        max=new PriorityQueue<Integer>((a,b)->(a-b));
    }
    
    public void addNum(int num) {
        if(!min.isEmpty()&&num<=min.peek()){
            min.offer(num);
            if(max.size()+1<min.size()){
                max.offer(min.poll());
            }
        }else{
            max.offer(num);
            if(min.size()<max.size()){
                min.offer(max.poll());
            }
        }
    }
    
    public double findMedian() {
        if(min.size()>max.size()){
            return min.peek();
        }else{
            return (min.peek()+max.peek())/2.0;
        }
    }
}
/**
 * Your MedianFinder object will be instantiated and called as such:
 * MedianFinder obj = new MedianFinder();
 * obj.addNum(num);
 * double param_2 = obj.findMedian();
 */

121. 买卖股票的最佳时机

https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/

easy

遍历记录最小值，和最大差值

class Solution {
    public int maxProfit(int[] prices) {
        int max=0;
        int min=Integer.MAX_VALUE;
        for(int i=0;i<prices.length;i++){
            if(min>prices[i]){
                min=prices[i];
            }else if(prices[i]-min>max){
                max=prices[i]-min;
            }
        }
        return max;
    }
}

55. 跳跃游戏

https://leetcode.cn/problems/jump-game/

mid

遍历，更新max，判断是否大于等于长度

class Solution {
    public boolean canJump(int[] nums) {
        int len=nums.length;
        int max=0;
        for(int i=0;i<len;i++){
            if(i<=max){
                max=Math.max(max,nums[i]+i);
            }
            if(max>=len-1){
                return true;
            }
        }
        return false;
    }
}

45. 跳跃游戏 II

https://leetcode.cn/problems/jump-game-ii/

mid

遍历到len-2
每次记录max
i=end 则更新end为max并step++;

class Solution {
    public int jump(int[] nums) {
        int len=nums.length;
        int step=0;
        int max=0;
        int end=0;
        for(int i=0;i<len-1;i++){
            max=Math.max(nums[i]+i,max);
            if(i==end){
                end=max;
                step++;
            }
        }
        return step;
    }
}

763. 划分字母区间

https://leetcode.cn/problems/partition-labels/

mid

先遍历一遍用数组记录下每个字母出现的最后位置
再次遍历
记录end为到当前位置为止的所有字母的最后位置的最大值
如果i==end意味着可以截取
记录长度为end-start+1
记录start=end+1

class Solution {
    public List<Integer> partitionLabels(String s) {
        List<Integer> res=new ArrayList<>();
        int[] arr=new int[26];
        for(int i=0;i<s.length();i++){
            arr[s.charAt(i)-'a']=i;
        }
        int end=0;
        int start=0;
        for(int i=0;i<s.length();i++){
            end=Math.max(end,arr[s.charAt(i)-'a']);
            if(end==i){
                res.add(end-start+1);
                start=end+1;
            }
        }
        return res;
    }
}

70. 爬楼梯

https://leetcode.cn/problems/climbing-stairs/

easy

动态规划
滚动数组


class Solution {
    public int climbStairs(int n) {
        int n1=0; int n2=0; int n3=1;
        for(int i=0;i<n;i++){
            n1=n2;
            n2=n3;
            n3=n1+n2;
        }
        return n3;
    }
}

118. 杨辉三角

https://leetcode.cn/problems/pascals-triangle/

easy



class Solution {
    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> res=new ArrayList<>();
        for(int i=0;i<numRows;i++){
            List<Integer> list=new ArrayList<>();
            for(int j=0;j<=i;j++){
                if(j==0||j==i){
                    list.add(1);
                }else{
                    list.add(res.get(i-1).get(j-1)+res.get(i-1).get(j));
                }
            }
            res.add(list);
        }
        return res;
    }
}

198. 打家劫舍

https://leetcode.cn/problems/house-robber/

mid

动态规划
先处理0,和1个房子的情况
然后初始化抢一号房子或二号房子
然后遍历

class Solution {
    public int rob(int[] nums) {
        if(nums==null||nums.length==0){
            return 0;
        }
        if(nums.length==1){
            return nums[0];
        }
        int first=nums[0];
        int second=Math.max(nums[0],nums[1]);
        for(int i=2;i<nums.length;i++){
            int temp=second;
            second=Math.max(first+nums[i],second);
            first=temp;
        }
        return second;
    }
}

279. 完全平方数

https://leetcode.cn/problems/perfect-squares/

mid

动态规划数组
遍历为数组赋值
遍历每个小于i的平方数
记录最小值
为i位置赋予最小值加一

class Solution {
    public int numSquares(int n) {
        int[] dq=new int[n+1];
        for(int i=1;i<=n;i++){
            int min=Integer.MAX_VALUE;
            for(int j=1;j*j<=i;j++){
                min=Math.min(min,dq[i-j*j]);
            }
            dq[i]=min+1;
        }
        return dq[n];
    }
}

322. 零钱兑换

https://leetcode.cn/problems/coin-change/

mid

与上题相似
但是由于不一定有解需要返回-1，所以动态规划数组里先放上一个最大值

class Solution {
    public int coinChange(int[] coins, int amount) {
        int[] dq=new int[amount+1];
        Arrays.fill(dq,amount+1);
        dq[0]=0;
        for(int i=1;i<=amount;i++){
            for(int j=0;j<coins.length;j++){
                if(coins[j]<=i){
                    dq[i]=Math.min(dq[i],dq[i-coins[j]]+1);
                }    
            }
        }
        return dq[amount]>amount? -1:dq[amount];
    }
}

139. 单词拆分

https://leetcode.cn/problems/word-break/

mid

转set去重


class Solution {
    public boolean wordBreak(String s, List<String> wordDict) {
        Set<String> set=new HashSet<>(wordDict);
        boolean[] dq=new boolean[s.length()+1];
        dq[0]=true;
        for(int i=1;i<=s.length();i++){
            for(int j=0;j<i;j++){
                if(dq[j]&&set.contains(s.substring(j,i))){
                    dq[i]=true;
                    break;
                }
            }
        }
        return dq[s.length()];
    }
}

300. 最长递增子序列

https://leetcode.cn/problems/longest-increasing-subsequence/

mid

动态规划
每个值先填充1，因为可以自成序列
遍历前面的值+1和当前值取最大值
遍历完更新全局最大值


class Solution {
    public int lengthOfLIS(int[] nums) {
        if(nums.length==0){
            return 0;
        }
        int[] dp=new int[nums.length];
        dp[0]=1;
        int max=1;
        for(int i=1;i<nums.length;i++){
            dp[i] = 1;
            for(int j=0;j<i;j++){
                if(nums[i]>nums[j]){
                    dp[i]=Math.max(dp[i],dp[j]+1);
                }
            }
            max=Math.max(max,dp[i]);
        }
        return max;
    }
}

152. 乘积最大子数组

https://leetcode.cn/problems/maximum-product-subarray/

mid

维护一个最大正数和一个最小负数


class Solution {
    public int maxProduct(int[] nums) {
        int len=nums.length;
        long max=nums[0];
        long min=nums[0];
        int res=nums[0];
        for(int i=1;i<len;i++){
            long mx=max;
            long mn=min;
            max=Math.max(Math.max(nums[i],nums[i]*mn),nums[i]*mx);
            min=Math.min(Math.min(nums[i],nums[i]*mx),nums[i]*mn);
            res=Math.max(res,(int)max);
        }
        return res;
    }
}

416. 分割等和子集

https://leetcode.cn/problems/partition-equal-subset-sum/

mid

先取长度小于2则返回false；
遍历计算sum和最大值
如果sum是奇数则返回false
Target为sum的一半
如果max大于target则返回false
定义动态规划二维数组
表示取0-n位是否能得到0-target
首先dp[0-n][0]都是true
Dp[0][num[0]]也是true



class Solution {
    public boolean canPartition(int[] nums) {
        int len=nums.length;
        if(len<2){
            return false;
        }
        int sum=0;int max=0;
        for(int i=0;i<len;i++){
            sum+=nums[i];
            max=Math.max(max,nums[i]);
        }
        if(sum%2!=0){
            return false;
        }
        int target=sum/2;
        if(max>target){
            return false;
        }
        boolean[][] dp=new boolean[len][target+1];
        for(int i=0;i<len;i++){
            dp[i][0]=true;
        }
        dp[0][nums[0]]=true;
        for(int i=1;i<len;i++){
            int num=nums[i];
            for(int j=1;j<=target;j++){
                if(num<=j){
                    dp[i][j]= dp[i-1][j]||dp[i-1][j-num];
                }else{
                    dp[i][j]=dp[i-1][j];
                }
            }
        }
        return dp[len-1][target];
    }
}
//简化
class Solution {
    public boolean canPartition(int[] nums) {
        int target=0;
        for(int num:nums){
            target+=num;
        }
        if(target%2!=0){
            return false;
        }
        target=target/2;
        boolean[] dp=new boolean[target+1];
        dp[0]=true;
        for(int num:nums){
            for(int j=target;j>=num;j--){
                dp[j]=dp[j] ||dp[j-num];
            }
        }
        return dp[target];
    }
}


32. 最长有效括号

https://leetcode.cn/problems/longest-valid-parentheses/

hard

用栈

class Solution {
    public int longestValidParentheses(String s) {
        Deque<Integer> stack=new LinkedList<>();
        int max=0;
        stack.push(-1);
        for(int i=0;i<s.length();i++){
            char c=s.charAt(i);
            if(c=='('){
                stack.push(i);
            }else{
                stack.pop();
                if(stack.isEmpty()){
                    stack.push(i);
                }else{
                    max=Math.max(max,i-stack.peek());
                }
            }
        }
        return max;
    }
}

62. 不同路径

https://leetcode.cn/problems/unique-paths/

mid

规律就是第一行和第一列都只有一种可能
dp[i][j]=dp[i-1][j]+dp[i][j-1];


class Solution {
    public int uniquePaths(int m, int n) {
        int[][] dp=new int[m][n];
        for(int i=0;i<m;i++){
            dp[i][0]=1;
        }
        for(int i=0;i<n;i++){
            dp[0][i]=1;
        }
        for(int i=1;i<m;i++){
            for(int j=1;j<n;j++){
                dp[i][j]=dp[i-1][j]+dp[i][j-1];
            }
        }
        return dp[m-1][n-1];
    }
}

64. 最小路径和

https://leetcode.cn/problems/minimum-path-sum/

mid

和上题相似
第一行和第一列只和前一个值有关
后面的都用上面或左边的最小值加当前值

class Solution {
    public int minPathSum(int[][] grid) {
        int m=grid.length;
        int n=grid[0].length;
        int[][] dp=new int[m][n];
        dp[0][0]=grid[0][0];
        for(int i=1;i<m;i++){
            dp[i][0]=dp[i-1][0]+grid[i][0];
        }
        for(int j=1;j<n;j++){
            dp[0][j]=dp[0][j-1]+grid[0][j];
        }
        for(int i=1;i<m;i++){
            for(int j=1;j<n;j++){
                dp[i][j]=Math.min(dp[i-1][j],dp[i][j-1])+grid[i][j];
            }
        }
        return dp[m-1][n-1];
    }
}

5. 最长回文子串

https://leetcode.cn/problems/longest-palindromic-substring/

mid

中心扩展


class Solution {
    public String longestPalindrome(String s) {
        int len=s.length();
        int ansl=0;
        int ansr=0;
        for(int i=0;i<2*len-1;i++){
            int l=i/2;
            int r=(i+1)/2;
            while(l>=0&&r<len&&s.charAt(l)==s.charAt(r)){
                l--;
                r++;
            }
            if(r-l>ansr-ansl){
                ansl=l+1;
                ansr=r;
            }
        }
        return s.substring(ansl,ansr);
    }
}

1143. 最长公共子序列

https://leetcode.cn/problems/longest-common-subsequence/

mid



class Solution {
    public int longestCommonSubsequence(String text1, String text2) {
        int len1=text1.length();
        int len2=text2.length();
        int[][] dp=new int [len1+1][len2+1];
        char[] arr1=text1.toCharArray();
        char[] arr2=text2.toCharArray();
        for(int i=0;i<=len1;i++){
            for(int j=0;j<=len2;j++){
                if(i==0||j==0){
                    dp[i][j]=0;
                }else if(arr1[i-1]==arr2[j-1]){
                    dp[i][j]=dp[i-1][j-1]+1;
                }else{
                    dp[i][j]=Math.max(dp[i-1][j],dp[i][j-1]);
                }
            }
        }
        return dp[len1][len2];
    }
}

72. 编辑距离

https://leetcode.cn/problems/edit-distance/

mid



class Solution {
    public int minDistance(String word1, String word2) {
        int len1=word1.length();
        int len2=word2.length();
        if(len1*len2==0){
            return len1+len2;
        }
        int[][] dp=new int[len1+1][len2+1];
        for(int i=0;i<=len1;i++){
            dp[i][0]=i;
        }
        for(int i=0;i<=len2;i++){
            dp[0][i]=i;
        }
        for(int i=1;i<=len1;i++){
            for(int j=1;j<=len2;j++){
                int left=dp[i][j-1];
                int top=dp[i-1][j];
                int before=dp[i-1][j-1];
                if(word1.charAt(i-1)!=word2.charAt(j-1)){
                    before+=1;
                }
                dp[i][j]=Math.min(before,Math.min(top+1,left+1));
            }
        }
        return dp[len1][len2];
    }
}

136. 只出现一次的数字

https://leetcode.cn/problems/single-number/

easy

用异或运算

class Solution {
    public int singleNumber(int[] nums) {
        int res=0;
        for(int i=0;i<nums.length;i++){
            res^=nums[i];
        }
        return res;
    }
}

169. 多数元素

https://leetcode.cn/problems/majority-element/

easy



class Solution {
    public int majorityElement(int[] nums) {
        int count=0;
        Integer candidate=null;
        for(int num:nums){
            if(count==0){
                candidate=num;
            }
            count+= candidate==num? 1:-1;
        }
        return candidate;
    }
}

75. 颜色分类

https://leetcode.cn/problems/sort-colors/

mid



class Solution {
    public void sortColors(int[] nums) {
        int l=0;
        for(int i=0;i<nums.length;i++){
            if(nums[i]==0){
                int temp=nums[i];
                nums[i]=nums[l];
                nums[l]=temp;
                l++;
            }
        }
        for(int i=l;i<nums.length;i++){
            if(nums[i]==1){
                int temp=nums[i];
                nums[i]=nums[l];
                nums[l]=temp;
                l++;
            }
        }
    }
}

31. 下一个排列

https://leetcode.cn/problems/next-permutation/

mid

定义l=-1
第一遍倒序遍历找i位置小于i+1位置的值赋予l
第二遍倒序遍历找l右边第一个大于l位置的值
交换
翻转l后面的值

class Solution {
    public void nextPermutation(int[] nums) {
        int l=-1;
        for(int i=nums.length-2;i>=0;i--){
            if(nums[i]<nums[i+1]){
                l=i;
                break;
            }
        }
        if(l>=0){
            for(int i=nums.length-1;i>l;i--){
                if(nums[i]>nums[l]){
                    swap(nums,l,i);
                    break;
                }
            }       
        }
        int start=l+1; int end=nums.length-1;
        while(start<end){
            swap(nums,start,end);
            start++;
            end--;
        }
    }
    public void swap(int[] nums,int i,int j){
        int temp=nums[i];
        nums[i]=nums[j];
        nums[j]=temp;
    }
}

287. 寻找重复数

https://leetcode.cn/problems/find-the-duplicate-number/

mid

类似链表找环的入口

class Solution {
    public int findDuplicate(int[] nums) {
        int slow=0;
        int fast=0;
        do{
            slow=nums[slow];
            fast=nums[nums[fast]];
        }while(fast!=slow);
        slow=0;
        while(fast!=slow){
            fast=nums[fast];
            slow=nums[slow];
        }
        return slow;
    }
}
